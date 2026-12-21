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
