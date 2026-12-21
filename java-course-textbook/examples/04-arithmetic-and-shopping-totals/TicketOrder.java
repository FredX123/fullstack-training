import java.util.Scanner;

public class TicketOrder {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Ticket quantity:");
            int quantity = input.nextInt();
            int priceCents = 1250;
            int totalCents = quantity * priceCents;
            System.out.println("Total cents: " + totalCents);
            System.out.println("Complete groups of 3: " + quantity / 3);
            System.out.println("Tickets left over: " + quantity % 3);
            System.out.println("Average per group: " + quantity / 3.0);
        }
    }
}
