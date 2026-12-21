import java.util.Scanner;

public class BalanceMenu {
    static int deposit(int balance, int amount) {
        return balance + amount;
    }

    static int withdraw(int balance, int amount) {
        return balance - amount;
    }

    public static void main(String[] args) {
        int balance = 100;
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Commands: show, deposit N, withdraw N, quit");
            boolean running = true;
            while (running && input.hasNext()) {
                String command = input.next();
                switch (command) {
                    case "show" -> System.out.println("Balance: " + balance);
                    case "deposit", "withdraw" -> {
                        if (!input.hasNextInt()) {
                            System.out.println("Amount must be an integer");
                            if (input.hasNextLine()) {
                                input.nextLine();
                            }
                            continue;
                        }
                        int amount = input.nextInt();
                        if (amount <= 0) {
                            System.out.println("Amount must be positive");
                        } else if (command.equals("withdraw") && amount > balance) {
                            System.out.println("Insufficient tokens");
                        } else if (command.equals("deposit") && amount > Integer.MAX_VALUE - balance) {
                            System.out.println("Balance limit reached");
                        } else {
                            balance = command.equals("deposit")
                                    ? deposit(balance, amount) : withdraw(balance, amount);
                            System.out.println("Balance: " + balance);
                        }
                    }
                    case "quit" -> running = false;
                    default -> System.out.println("Unknown command");
                }
            }
            System.out.println("Goodbye");
        }
    }
}
