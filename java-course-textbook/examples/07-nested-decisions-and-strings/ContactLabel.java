import java.util.Locale;
import java.util.Scanner;

public class ContactLabel {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Contact label (name@place):");
            String label = input.nextLine().strip();
            int separator = label.indexOf('@');
            if (separator > 0) {
                if (separator < label.length() - 1) {
                    String name = label.substring(0, separator);
                    String place = label.substring(separator + 1);
                    System.out.println("Name: " + name);
                    System.out.println("Place: " + place.toLowerCase(Locale.ROOT));
                    System.out.println("Is admin: " + name.equalsIgnoreCase("admin"));
                } else {
                    System.out.println("Missing place");
                }
            } else {
                System.out.println("Missing name or separator");
            }
        }
    }
}
