import java.util.Scanner;

public class WorkshopSearch {
    static int find(String[] names, String target) {
        for (int i = 0; i < names.length; i++) {
            if (names[i].equalsIgnoreCase(target)) {
                return i;
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Number of workshops (0..10):");
            int count = Integer.parseInt(input.nextLine());
            if (count < 0 || count > 10) {
                System.out.println("Invalid count");
                return;
            }
            String[] names = new String[count];
            for (int i = 0; i < names.length; i++) {
                names[i] = input.nextLine();
            }
            System.out.println("Search for:");
            String target = input.nextLine();
            int index = find(names, target);
            System.out.println(index >= 0 ? "Found at index " + index : "Not found");
        }
    }
}
