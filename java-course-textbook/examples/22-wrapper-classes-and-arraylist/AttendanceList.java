import java.util.ArrayList;
import java.util.List;

public class AttendanceList {
    public static void main(String[] args) {
        List<Integer> counts = new ArrayList<>();
        counts.add(10);
        counts.add(Integer.parseInt("12"));
        counts.add(10);
        counts.set(1, 14);
        counts.remove(Integer.valueOf(10));
        int total = 0;
        for (int count : counts) {
            total += count;
        }
        System.out.println(counts);
        System.out.println("Total: " + total);
        System.out.println("First: " + counts.get(0));
    }
}
