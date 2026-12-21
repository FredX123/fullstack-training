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
