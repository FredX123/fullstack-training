import java.util.Random;
import java.util.Scanner;

public class SymbolGame {
    static int payout(String[] row, int bet) {
        if (row[0].equals(row[1]) && row[1].equals(row[2])) {
            return bet * 5;
        }
        if (row[0].equals(row[1]) || row[1].equals(row[2]) || row[0].equals(row[2])) {
            return bet * 2;
        }
        return 0;
    }

    public static void main(String[] args) {
        String[] symbols = {"sun", "moon", "star"};
        Random random = new Random(42);
        int balance = 20;
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Play-token bet (1..20), or 0 to stop:");
            while (balance > 0 && input.hasNextInt()) {
                int bet = input.nextInt();
                if (bet == 0) {
                    break;
                }
                if (bet < 1 || bet > balance || bet > 20) {
                    System.out.println("Invalid bet");
                    continue;
                }
                String[] row = new String[3];
                for (int i = 0; i < row.length; i++) {
                    row[i] = symbols[random.nextInt(symbols.length)];
                }
                balance = balance - bet + payout(row, bet);
                System.out.println(String.join(" | ", row));
                System.out.println("Balance: " + balance);
            }
        }
    }
}
