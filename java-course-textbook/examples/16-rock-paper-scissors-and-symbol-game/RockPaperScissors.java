import java.util.Locale;
import java.util.Random;
import java.util.Scanner;

public class RockPaperScissors {
    static boolean valid(String choice) {
        return choice.equals("rock") || choice.equals("paper") || choice.equals("scissors");
    }

    static String outcome(String player, String computer) {
        if (player.equals(computer)) {
            return "Draw";
        }
        boolean wins = player.equals("rock") && computer.equals("scissors")
                || player.equals("paper") && computer.equals("rock")
                || player.equals("scissors") && computer.equals("paper");
        return wins ? "Win" : "Loss";
    }

    public static void main(String[] args) {
        String[] choices = {"rock", "paper", "scissors"};
        Random random = new Random(42);
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("rock/paper/scissors, or quit:");
            while (input.hasNextLine()) {
                String player = input.nextLine().strip().toLowerCase(Locale.ROOT);
                if (player.equals("quit")) {
                    break;
                }
                if (!valid(player)) {
                    System.out.println("Invalid choice");
                    continue;
                }
                String computer = choices[random.nextInt(choices.length)];
                System.out.println("Computer: " + computer + "; " + outcome(player, computer));
            }
        }
    }
}
