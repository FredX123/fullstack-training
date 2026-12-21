public class SeatGrid {
    public static void main(String[] args) {
        for (int row = 1; row <= 3; row++) {
            for (int column = 1; column <= 4; column++) {
                if (column == 2) {
                    continue;
                }
                System.out.print(row + ":" + column + " ");
            }
            System.out.println();
        }
        for (int seat = 1; seat <= 10; seat++) {
            if (seat == 4) {
                break;
            }
            System.out.println("Seat " + seat);
        }
    }
}
