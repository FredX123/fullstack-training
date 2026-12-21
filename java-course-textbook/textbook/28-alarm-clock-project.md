<a id="chapter-28"></a>

# Chapter 28 — Final project: a small alarm clock

<!-- BEGIN classroom -->
[Previous: Threads and concurrent work](27-threads-and-concurrent-work.md) · [Course index](../README.md)

[Topics](#topics-and-examples) · [Examples](#example-alarmclock) · **[Student worksheet](../exercises/28-alarm-clock-project-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-28"></a>
**Prerequisites:** Review Chapters 23–27: parsing failures, time and thread termination.

**Prepare for this chapter:**

- Open [AlarmClock.java](../examples/28-alarm-clock-project/AlarmClock.java); run --check, --demo and --cancel-demo as bounded silent demonstrations.
- Verify [tone.wav](../fixtures/tone.wav) before optional playback. Explain that the process must stay running and Enter closes it; it is not an operating-system alarm service.

**Prediction question:** “If the requested time equals now, should it ring immediately or tomorrow? Who requests cancellation and who closes resources?”

<a id="route-28"></a>
## Topics and examples

- [Integrate a small set of explicit responsibilities](#integrate-a-small-set-of-explicit-responsibilities)
- [Parse a time without guessing](#parse-a-time-without-guessing)
- [Convert a local request to a timeline target](#convert-a-local-request-to-a-timeline-target)
- [Wait without an endless busy loop](#wait-without-an-endless-busy-loop)
- [Own resources until cancellation finishes](#own-resources-until-cancellation-finishes)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| AlarmClock | [View example](#example-alarmclock) | [Open source](../examples/28-alarm-clock-project/AlarmClock.java) |

**Demonstration focus:** Check target calculation with a fixed clock, then silent ringing and cancellation. Add optional audio last and inspect time, thread and resource boundaries separately.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 11:31:02–12:00:00 · **Study:** about 150 minutes, excluding exercises.

**Prerequisites:** Chapters 23–27. **Java baseline:** 21.

**Learning goals:**

- Course project: alarm clock; original companion implementation.
- Parse and validate a target time.
- Coordinate waiting, user control, and audio.
- Release resources and handle interruption.
- Deterministic time checks and manual audio verification (supplement).

**Watch alongside:**

- [11:31:02 — alarm clock](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=41462s), [matching section](#integrate-a-small-set-of-explicit-responsibilities).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-28"></a>

<!-- BEGIN lesson-body -->
<a id="video-71"></a>
<a id="topic-28-01"></a>
## Integrate a small set of explicit responsibilities

The course ends with an alarm clock that plays audio. This original companion combines input parsing, date/time modeling, a worker thread, cancellation, and optional WAV playback. Its scope is one alarm in a running desktop process. It is not an operating-system alarm service, a persistent scheduler, or a guarantee that a sleeping computer will wake to ring.

Define behavior before integrating APIs. The user supplies `HH:mm:ss`. The next occurrence in the system's current zone is selected; an equal or earlier local time means the next calendar day. A worker waits until the target instant. Pressing Enter cancels waiting or stops playback, and cleanup finishes before the application exits. Automated modes test time calculation and a short silent ring without requiring speakers.

<!-- BEGIN example:28-alarm-clock-project/AlarmClock.java -->
<a id="examples-28"></a>

<a id="example-28-alarmclock"></a>

### Example: AlarmClock

**Complete runnable example:** [AlarmClock.java](../examples/28-alarm-clock-project/AlarmClock.java)

```java
import java.io.IOException;
import java.nio.file.Path;
import java.time.Clock;
import java.time.Duration;
import java.time.Instant;
import java.time.LocalTime;
import java.time.ZoneId;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.time.format.DateTimeParseException;
import java.time.format.ResolverStyle;
import java.util.Scanner;
import javax.sound.sampled.AudioInputStream;
import javax.sound.sampled.AudioSystem;
import javax.sound.sampled.Clip;
import javax.sound.sampled.LineUnavailableException;
import javax.sound.sampled.UnsupportedAudioFileException;

public class AlarmClock {
    static Instant nextAlarm(LocalTime time, Clock clock) {
        ZonedDateTime now = ZonedDateTime.now(clock);
        ZonedDateTime candidate = now.toLocalDate().atTime(time).atZone(clock.getZone());
        if (!candidate.toInstant().isAfter(now.toInstant())) {
            candidate = now.toLocalDate().plusDays(1).atTime(time).atZone(clock.getZone());
        }
        return candidate.toInstant();
    }

    static LocalTime parseTime(String text) {
        DateTimeFormatter format = DateTimeFormatter.ofPattern("HH:mm:ss")
                .withResolverStyle(ResolverStyle.STRICT);
        return LocalTime.parse(text, format);
    }

    static void waitAndRing(Instant target, Clock clock, Path audioFile) {
        try {
            while (Instant.now(clock).isBefore(target)) {
                long millis = Duration.between(Instant.now(clock), target).toMillis();
                Thread.sleep(Math.max(1, Math.min(100, millis)));
            }
            if (Thread.currentThread().isInterrupted()) {
                return;
            }
            if (audioFile == null) {
                System.out.println("Ringing (audio disabled).");
                return;
            }
            try (AudioInputStream audio = AudioSystem.getAudioInputStream(audioFile.toFile());
                    Clip clip = AudioSystem.getClip()) {
                clip.open(audio);
                clip.loop(Clip.LOOP_CONTINUOUSLY);
                System.out.println("Ringing; press Enter to stop.");
                while (!Thread.currentThread().isInterrupted()) {
                    Thread.sleep(100);
                }
            }
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
        } catch (IOException | UnsupportedAudioFileException | LineUnavailableException error) {
            System.out.println("Audio unavailable: " + error.getClass().getSimpleName());
        } catch (IllegalArgumentException error) {
            System.out.println("No compatible audio line");
        }
    }

    public static void main(String[] args) throws InterruptedException {
        if (args.length > 0 && args[0].equals("--check")) {
            Clock fixed = Clock.fixed(Instant.parse("2026-11-14T15:30:00Z"), ZoneId.of("UTC"));
            System.out.println("Wait seconds: " + Duration.between(fixed.instant(),
                    nextAlarm(parseTime("15:30:05"), fixed)).toSeconds());
            System.out.println("Equal time waits: " + Duration.between(fixed.instant(),
                    nextAlarm(parseTime("15:30:00"), fixed)).toSeconds());
            try {
                parseTime("25:00:00");
            } catch (DateTimeParseException error) {
                System.out.println("Invalid time rejected");
            }
            return;
        }
        Clock clock = Clock.systemDefaultZone();
        if (args.length > 0 && args[0].equals("--cancel-demo")) {
            Instant target = clock.instant().plusSeconds(60);
            Thread worker = new Thread(() -> waitAndRing(target, clock, null));
            worker.start();
            worker.interrupt();
            worker.join();
            System.out.println("Cancelled before ringing.");
            return;
        }
        if (args.length > 0 && args[0].equals("--demo")) {
            Thread worker = new Thread(() -> waitAndRing(clock.instant().plusMillis(50), clock, null));
            worker.start();
            worker.join();
            return;
        }
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Alarm time HH:mm:ss:");
            LocalTime time;
            try {
                time = parseTime(input.nextLine());
            } catch (DateTimeParseException error) {
                System.out.println("Invalid time");
                return;
            }
            Instant target = nextAlarm(time, clock);
            Path file = args.length == 0 ? null : Path.of(args[0]);
            Thread worker = new Thread(() -> waitAndRing(target, clock, file), "alarm");
            worker.start();
            System.out.println("Press Enter to cancel or close the alarm.");
            if (input.hasNextLine()) {
                input.nextLine();
            }
            worker.interrupt();
            worker.join();
            System.out.println("Alarm closed.");
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/28-alarm-clock-project/AlarmClock.java
java -cp .java-build AlarmClock --check
```

Expected standard output (not including terminal echoes of typed input):

```text
Wait seconds: 5
Equal time waits: 86400
Invalid time rejected
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:28-alarm-clock-project/AlarmClock.java -->

<a id="topic-28-02"></a>
## Parse a time without guessing

`parseTime` uses an explicit pattern and strict resolver style. Inputs such as `25:00:00` are rejected. This avoids silently accepting an out-of-range clock time under a lenient interpretation. A fixed pattern also communicates that the program expects seconds rather than attempting to guess several input conventions.

The narrow DateTimeParseException catch reports invalid input and returns before starting a worker. EOF before the first answer is outside this interactive example's initial-input assumption; an extension can check availability before reading. Keep that case distinct from a supplied but invalid time. The later cancellation read does check availability, so EOF after scheduling acts like cancellation.

<a id="topic-28-03"></a>
## Convert a local request to a timeline target

`nextAlarm` gets a ZonedDateTime from the supplied Clock, combines today's local date with the requested LocalTime, and resolves it in the clock's zone. If the resulting instant is not after now, it chooses the next date. Using an explicit clock makes the rule testable: `--check` fixes now at 15:30 UTC and verifies both a five-second wait and the equal-time next-day rule.

Daylight-saving transitions can create nonexistent or repeated local times. `atZone` uses Java's documented default resolution: a gap is adjusted forward, and an overlap normally selects the earlier offset. This small program accepts that policy. A production appointment system should expose an explicit ambiguity policy and test transition dates. A calendar day in a local zone is not always exactly 86,400 seconds; the equal-time check uses UTC, where that particular expected interval applies.

<a id="topic-28-04"></a>
## Wait without an endless busy loop

The worker compares the current instant to its target and sleeps for a bounded interval, at most one hundred milliseconds per iteration. The lower bound of one millisecond avoids a zero-millisecond spin when the remaining duration rounds down. Rechecking the wall clock allows it to notice clock changes, but those changes can still affect when the alarm rings. This is an educational wall-clock alarm, not a precision timing instrument.

Interruption exits the wait through InterruptedException or the explicit status check before ringing. Restoring the interrupted flag retains the cancellation signal. The worker's Clock is a real advancing system clock in interactive and demo modes; the fixed clock is used only for pure target calculations. A fixed clock in the wait loop would never advance to a later target.

```mermaid
stateDiagram-v2
    [*] --> Parsing
    Parsing --> Closed: invalid input
    Parsing --> Waiting: valid target
    Waiting --> Ringing: target reached
    Waiting --> Closed: cancel / EOF
    Ringing --> Closed: Enter / EOF
    Ringing --> Closed: audio unavailable
```

<a id="topic-28-05"></a>
## Own resources until cancellation finishes

When a WAV path is supplied, the worker opens AudioInputStream and Clip in try-with-resources, loads the data, and loops playback. Enter interrupts the worker; its sleep responds, and the resource scope closes both audio objects. The main thread joins the worker before printing the final closed message. This ordering makes “closed” describe completed cleanup rather than merely a request sent to another thread.

Without an audio path the alarm prints a silent ring message. `--demo` schedules a short silent run and joins automatically. Manual playback can use `fixtures/tone.wav`, or a compatible user-provided WAV. Audio errors report the unavailable capability; the program does not claim that sound played. Audible playback and user timing still require a manual device check.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-28"></a>
## Student practice

**[Open the student worksheet](../exercises/28-alarm-clock-project-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-28"></a>
## Recap and next steps

Test parsing separately from scheduling, scheduling separately from waiting, and waiting separately from audio. The automated cases cover fixed target calculations, rejected time, bounded silent ringing, and immediate cancellation. Device-dependent playback remains explicitly unverified. A successful compile proves type and syntax consistency, not punctual ringing under every operating-system condition.

Common mistakes include comparing only hour/minute fields, spinning without sleep, passing a nonadvancing test clock to a real wait, interrupting without joining, and leaving a clip open. Interview questions include “Why does the target become an Instant?” and “What behavior does the fixed clock make testable?”

Check that you can describe every transition, explain why cancellation releases audio, and identify the project's limits without inventing guarantees. As a final independent variation, add a display-only remaining-time calculation while keeping the clock conversion, cancellation, and resource ownership rules intact.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/28-alarm-clock-project-practice.md) · [Back to top](#chapter-28--final-project-a-small-alarm-clock)
<!-- END navigation -->
