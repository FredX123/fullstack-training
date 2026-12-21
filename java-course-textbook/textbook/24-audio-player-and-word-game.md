<a id="chapter-24"></a>

# Chapter 24 — File-backed games and desktop audio

<!-- BEGIN classroom -->
[Previous: Exceptions and text files](23-exceptions-and-text-files.md) · [Course index](../README.md) · [Next: Dates, anonymous classes, and scheduled tasks](25-dates-anonymous-classes-and-timers.md)

[Topics](#topics-and-examples) · [Examples](#example-wavplayer) · **[Student worksheet](../exercises/24-audio-player-and-word-game-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-24"></a>
**Prerequisites:** Complete Chapter 23 I/O and resource cleanup.

**Prepare for this chapter:**

- Open [WavPlayer.java](../examples/24-audio-player-and-word-game/WavPlayer.java) and [WordGame.java](../examples/24-audio-player-and-word-game/WordGame.java); check [tone.wav](../fixtures/tone.wav) and [words.txt](../fixtures/words.txt) exist.
- Use --inspect without an output device first. Check devices and volume before playback; prepare duplicate guesses, invalid input and an empty word list.

**Prediction question:** “Should repeating the same wrong letter cost another attempt? Does successful decoding prove anyone heard sound?”

<a id="route-24"></a>
## Topics and examples

- [Treat audio as a resource with state](#treat-audio-as-a-resource-with-state)
- [Load a word list into a game model](#load-a-word-list-into-a-game-model)
- [Make each input category explicit](#make-each-input-category-explicit)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| WavPlayer | [View example](#example-wavplayer) | [Open source](../examples/24-audio-player-and-word-game/WavPlayer.java) |
| WordGame | [View example](#example-wordgame) | [Open source](../examples/24-audio-player-and-word-game/WordGame.java) |

**Demonstration focus:** Inspect audio information before optional play/stop/reset controls. Trace guesses, masks and game exits through explicit state.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 09:28:50–10:11:42 · **Study:** about 150 minutes, excluding exercises.

**Prerequisites:** Chapter 23. **Java baseline:** 21.

**Learning goals:**

- Course project: music player; original WAV-control companion.
- Audio resources, Clip lifecycle, and environment requirements.
- Course project: hangman; original word-guessing companion.
- Reading a word list, tracking guesses, and ending a game.

**Watch alongside:**

- [09:28:50 — music player](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=34130s), [matching section](#treat-audio-as-a-resource-with-state).
- [09:43:10 — hangman game](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=34990s), [matching section](#load-a-word-list-into-a-game-model).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-24"></a>

<!-- BEGIN lesson-body -->
<a id="video-60"></a>
<a id="topic-24-01"></a>
## Treat audio as a resource with state

The course's music player introduces the sampled-audio API. A small WAV file can be decoded into an AudioInputStream, loaded into a Clip, and controlled with start, stop, and position changes. Standard providers support particular encodings and devices; a filename ending in `.wav` alone does not guarantee a supported format. MP3 playback is not promised by this example.

The fixtures include a short original generated tone, so no copyrighted music is distributed. Regenerate it with `python scripts/make_fixtures.py`. Its PCM data has 2,000 mono frames at 8,000 frames per second, lasting one quarter of a second. The inspect mode reads its format without requesting an output device, which makes it suitable for automated checks.

<!-- BEGIN example:24-audio-player-and-word-game/WavPlayer.java -->
<a id="examples-24"></a>

<a id="example-24-wavplayer"></a>

### Example: WavPlayer

**Complete runnable example:** [WavPlayer.java](../examples/24-audio-player-and-word-game/WavPlayer.java)

```java
import java.io.IOException;
import java.nio.file.Path;
import java.util.Locale;
import java.util.Scanner;
import javax.sound.sampled.AudioInputStream;
import javax.sound.sampled.AudioSystem;
import javax.sound.sampled.Clip;
import javax.sound.sampled.LineUnavailableException;
import javax.sound.sampled.UnsupportedAudioFileException;

public class WavPlayer {
    public static void main(String[] args) {
        if (args.length == 0) {
            System.out.println("Usage: WavPlayer path-to-wav [--inspect]");
            return;
        }
        try (AudioInputStream audio = AudioSystem.getAudioInputStream(Path.of(args[0]).toFile())) {
            if (args.length > 1 && args[1].equals("--inspect")) {
                System.out.println("Frames: " + audio.getFrameLength());
                System.out.printf(Locale.ROOT, "Sample rate: %.0f%n", audio.getFormat().getSampleRate());
                return;
            }
            try (Clip clip = AudioSystem.getClip(); Scanner input = new Scanner(System.in)) {
                clip.open(audio);
                System.out.println("Commands: play, stop, reset, quit");
                while (input.hasNextLine()) {
                    switch (input.nextLine().strip()) {
                        case "play" -> clip.start();
                        case "stop" -> clip.stop();
                        case "reset" -> { clip.stop(); clip.setFramePosition(0); }
                        case "quit" -> { return; }
                        default -> System.out.println("Unknown command");
                    }
                }
            }
        } catch (UnsupportedAudioFileException | IOException | LineUnavailableException error) {
            System.out.println("Audio unavailable: " + error.getClass().getSimpleName());
        } catch (IllegalArgumentException error) {
            System.out.println("No compatible audio line");
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/24-audio-player-and-word-game/WavPlayer.java
java -cp .java-build WavPlayer fixtures/tone.wav --inspect
```

Expected standard output (not including terminal echoes of typed input):

```text
Frames: 2000
Sample rate: 8000
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:24-audio-player-and-word-game/WavPlayer.java -->

Run without `--inspect` to use the manual command loop. `play` starts or resumes from the current position, `stop` pauses progression, and `reset` stops and moves to frame zero. After playback reaches the end, reset before starting again. The program loads audio once; it does not reread the file for every command.

Both AudioInputStream and Clip support AutoCloseable. Clip inherits that contract through DataLine and Line. The caption discussion implies otherwise at one point; this companion follows the [Java 21 Clip API](https://docs.oracle.com/en/java/javase/21/docs/api/java.desktop/javax/sound/sampled/Clip.html). Try-with-resources closes the clip on quit, EOF, or failure. A `return` inside the try body still triggers that cleanup.

```mermaid
stateDiagram-v2
    [*] --> Loaded
    Loaded --> Playing: play
    Playing --> Stopped: stop or end
    Stopped --> Playing: play
    Playing --> Loaded: reset
    Stopped --> Loaded: reset
    Loaded --> Closed: quit / EOF
    Playing --> Closed: quit / EOF
    Stopped --> Closed: quit / EOF
```

The command and file logic can be compiled and decoded automatically, but audible playback depends on an available compatible mixer and device. A test that parses the WAV header does not prove you heard a sound. Keep that limitation explicit. Catch expected format, I/O, and line failures; report them rather than silently claiming playback succeeded.

<a id="video-61"></a>
<a id="topic-24-02"></a>
## Load a word list into a game model

The original word-game companion reads candidate words, selects one, tracks guesses, and ends when all letters are revealed, six distinct wrong letters are used, or input ends. The fixture word list contains an original example word, `prism`, so the documented run is predictable. A larger list can be supplied without changing the selection algorithm.

<!-- BEGIN example:24-audio-player-and-word-game/WordGame.java -->
<a id="example-24-wordgame"></a>

### Example: WordGame

**Complete runnable example:** [WordGame.java](../examples/24-audio-player-and-word-game/WordGame.java)

```java
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Random;
import java.util.Scanner;

public class WordGame {
    static String hidden(String secret, String guesses) {
        StringBuilder display = new StringBuilder();
        for (int i = 0; i < secret.length(); i++) {
            char letter = secret.charAt(i);
            display.append(guesses.indexOf(letter) >= 0 ? letter : '_');
        }
        return display.toString();
    }

    public static void main(String[] args) throws IOException {
        if (args.length == 0) {
            System.out.println("Usage: WordGame word-list-path");
            return;
        }
        List<String> words = new ArrayList<>();
        for (String line : Files.readAllLines(Path.of(args[0]), StandardCharsets.UTF_8)) {
            String word = line.strip().toLowerCase(Locale.ROOT);
            if (word.matches("[a-z]+")) {
                words.add(word);
            }
        }
        if (words.isEmpty()) {
            System.out.println("Word list has no valid words");
            return;
        }
        String secret = words.get(new Random(42).nextInt(words.size()));
        String guesses = "";
        int misses = 0;
        try (Scanner input = new Scanner(System.in)) {
            while (misses < 6 && hidden(secret, guesses).contains("_") && input.hasNextLine()) {
                System.out.println(hidden(secret, guesses));
                String guess = input.nextLine().strip().toLowerCase(Locale.ROOT);
                if (!guess.matches("[a-z]")) {
                    System.out.println("Enter one letter a-z");
                    continue;
                }
                char letter = guess.charAt(0);
                if (guesses.indexOf(letter) >= 0) {
                    System.out.println("Already guessed");
                    continue;
                }
                guesses += letter;
                if (secret.indexOf(letter) < 0) {
                    misses++;
                }
            }
        }
        String result = hidden(secret, guesses).contains("_") ? "Round ended" : "You win";
        System.out.println(result + ": " + secret + "; misses=" + misses);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/24-audio-player-and-word-game/WordGame.java
java -cp .java-build WordGame fixtures/words.txt
```

Supply these input lines in order:

```text
p
r
i
s
m
```

Expected standard output (not including terminal echoes of typed input):

```text
_____
p____
pr___
pri__
pris_
You win: prism; misses=0
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:24-audio-player-and-word-game/WordGame.java -->

The program strips and lowercases lines, accepting only nonempty ASCII words that match `[a-z]+`. This limited alphabet is a deliberate contract that keeps a char-based demonstration understandable. It is not a complete multilingual word game. Blank and numeric lines are excluded, and an empty valid-word list is rejected before calling `nextInt(words.size())`, whose bound must be positive.

`hidden` is a pure rendering helper: it derives visible letters and underscores from the secret and the guessed letters. It uses StringBuilder to accumulate characters without repeatedly concatenating an expanding string inside the loop. The actual game state is the secret, accumulated unique guesses, and miss count, not the displayed mask alone.

<a id="topic-24-03"></a>
## Make each input category explicit

An invalid line is rejected before changing state. A repeated letter is reported without consuming another miss. A new correct letter can reveal several positions at once. A new wrong letter increments misses. These distinctions prevent common defects such as penalizing a duplicate, revealing only the first matching position, or letting invalid strings count as multiple guesses.

The while condition checks both the miss limit and whether underscores remain. It also checks availability of a next line. Because that availability test can fail before the body begins, the program does not print an extra mask after EOF. The final result says “Round ended” rather than “You lost” when input simply ends early; the text reflects what the program actually knows.

Test a complete win, six distinct misses, repeated input, multi-character input, an empty list, and EOF. Tests of `hidden` should include repeated letters in the secret, because a word with all unique letters cannot reveal a bug that updates only one position. The public output cases verify key interactions; the private exercises add focused state checks.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-24"></a>
## Student practice

**[Open the student worksheet](../exercises/24-audio-player-and-word-game-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-24"></a>
## Recap and next steps

Audio and files introduce environmental dependencies, while a game introduces state transitions. Separate deterministic logic from device behavior. Common mistakes include assuming a file extension proves an encoding, forgetting Clip cleanup, selecting from an empty word list, counting repeated guesses twice, and confusing EOF with an incorrect guess. Interview questions include “What can an audio inspect test prove?” and “Which method can be tested without input or randomness?”

Check that you can explain both resource lifetimes and every word-game state variable. Modify the included word list, predict a fixed-seed selection, and add a mask test using a word with repeated letters. Manual audio verification remains a separate task from automated decoding.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/24-audio-player-and-word-game-practice.md) · [Back to top](#chapter-24--file-backed-games-and-desktop-audio) · [Next: Dates, anonymous classes, and scheduled tasks](25-dates-anonymous-classes-and-timers.md)
<!-- END navigation -->
