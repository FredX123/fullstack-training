public class Registration {
    public static void main(String[] args) {
        String name = "Mina";
        int guests = 3;
        double hours = 1.5;
        char room = 'B';
        boolean confirmed = true;
        int copiedGuests = guests;
        guests = 4;
        System.out.println(name + ": room " + room);
        System.out.println("Guests: " + guests + ", earlier: " + copiedGuests);
        System.out.println("Hours: " + hours);
        System.out.println("Confirmed: " + confirmed);
    }
}
