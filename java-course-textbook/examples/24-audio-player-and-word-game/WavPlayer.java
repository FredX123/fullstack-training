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
