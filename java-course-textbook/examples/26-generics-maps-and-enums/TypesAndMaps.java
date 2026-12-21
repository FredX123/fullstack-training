import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;
import java.util.TreeSet;

public class TypesAndMaps {
    static class Box<T> {
        private final T item;
        Box(T item) { this.item = item; }
        T get() { return item; }
    }

    enum ReservationState {
        PENDING("Awaiting review"), CONFIRMED("Ready"), CANCELLED("Closed");
        private final String label;
        ReservationState(String label) { this.label = label; }
        String label() { return label; }
    }

    public static void main(String[] args) {
        Box<String> box = new Box<>("Prisms");
        String[] categories = {"light", "sound", "light"};
        Map<String, Integer> counts = new HashMap<>();
        Set<String> distinct = new HashSet<>();
        for (String category : categories) {
            counts.put(category, counts.getOrDefault(category, 0) + 1);
            distinct.add(category);
        }
        System.out.println("Box: " + box.get());
        for (String key : new TreeSet<>(counts.keySet())) {
            System.out.println(key + ": " + counts.get(key));
        }
        System.out.println("Distinct: " + distinct.size());
        ReservationState state = ReservationState.CONFIRMED;
        String action = switch (state) {
            case PENDING -> "Review";
            case CONFIRMED -> "Admit";
            case CANCELLED -> "Decline";
        };
        System.out.println(state + ": " + state.label() + "; " + action);
    }
}
