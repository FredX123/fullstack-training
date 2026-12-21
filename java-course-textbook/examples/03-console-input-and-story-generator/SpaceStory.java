import java.util.Scanner;

public class SpaceStory {
    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Explorer name:");
            String explorer = input.nextLine();
            System.out.println("A describing word:");
            String adjective = input.nextLine();
            System.out.println("A planet:");
            String planet = input.nextLine();
            System.out.println(explorer + " found a " + adjective + " robot on " + planet + ".");
        }
    }
}
