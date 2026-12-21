"""Compile Java 21 sources and check documented outputs in isolated directories."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def normalize(text):
    return text.replace("\r\n", "\n").rstrip("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-private", action="store_true", help="Also compile and run local solution checks")
    args = parser.parse_args()
    manifest = json.loads((ROOT / "examples/manifest.json").read_text(encoding="utf-8"))
    units = manifest["examples"]
    if args.include_private:
        private = ROOT / "instructor-private/solutions/manifest.json"
        units += json.loads(private.read_text(encoding="utf-8"))["examples"]
    javac, java = shutil.which("javac"), shutil.which("java")
    if not javac or not java:
        raise SystemExit("Install JDK 21+ and put javac and java on PATH.")
    sources = sorted({ROOT / item["source"] for item in units})
    discovered = set((ROOT / "examples").rglob("*.java"))
    if args.include_private:
        discovered |= set((ROOT / "instructor-private/solutions").rglob("*.java"))
    if set(sources) != discovered:
        raise SystemExit("Manifest does not cover exactly the discovered Java files.")
    results = []
    with tempfile.TemporaryDirectory(prefix="java-book-") as temporary:
        classes = Path(temporary) / "classes"
        classes.mkdir()
        compiled = subprocess.run([javac, "--release", "21", "-encoding", "UTF-8", "-Xlint:all",
                                   "-d", str(classes), *map(str, sources)], capture_output=True, text=True, encoding="utf-8", timeout=90)
        if compiled.returncode:
            print(compiled.stderr)
            raise SystemExit(compiled.returncode)
        work = [(item, case, index) for item in units for index, case in enumerate(item["cases"])]

        def run(entry):
            item, case, index = entry
            cwd = Path(temporary) / f"{item['class']}-{index}"
            cwd.mkdir()
            arguments = [a.replace("{fixtures}", str(ROOT / "fixtures")) for a in case.get("args", [])]
            try:
                process = subprocess.run([java, "-Dfile.encoding=UTF-8", "-cp", str(classes), item["class"], *arguments],
                                         input=case.get("stdin", ""), capture_output=True, text=True,
                                         encoding="utf-8", cwd=cwd, timeout=case.get("timeout", 10))
                passed = process.returncode == case.get("exit", 0) and normalize(process.stdout) == normalize(case["stdout"])
                for name, expected in case.get("files", {}).items():
                    file = cwd / name
                    passed = passed and file.exists() and normalize(file.read_text(encoding="utf-8")) == normalize(expected)
                result = {"class": item["class"], "case": case["name"], "passed": passed}
                if not passed:
                    result.update(expected=case["stdout"], actual=process.stdout, stderr=process.stderr, exit=process.returncode)
                return result
            except subprocess.TimeoutExpired:
                return {"class": item["class"], "case": case["name"], "passed": False, "error": "timeout"}

        with ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(run, work))
    report = {"java_version": subprocess.run([java, "-version"], capture_output=True, text=True).stderr.strip(),
              "release": 21, "sources_compiled": len(sources), "cases": len(results),
              "passed": sum(result["passed"] for result in results), "include_private": args.include_private,
              "compiler_warnings": compiled.stderr, "results": results,
              "audio_limitation": "Audio decoding tested; audible playback and real-time accuracy not verified."}
    destination = ROOT / ("instructor-private/validation_report.json" if args.include_private else "source/example_validation.json")
    destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Compiled {len(sources)} sources with --release 21. Passed {report['passed']}/{len(results)} cases.")
    for result in results:
        if not result["passed"]:
            print(json.dumps(result, ensure_ascii=True))
    if compiled.stderr:
        print(compiled.stderr)
    return int(report["passed"] != len(results))


if __name__ == "__main__":
    raise SystemExit(main())
