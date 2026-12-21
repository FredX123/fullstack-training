import java.util.List;
import java.util.Locale;

public class StreamReport {
    public static void main(String[] args) {
        List<String> titles = List.of("prisms", "echoes", "light");
        List<String> result = titles.stream()
                .filter(title -> title.length() > 5)
                .map(title -> title.toUpperCase(Locale.ROOT))
                .sorted()
                .toList();
        System.out.println(result);
        int letters = titles.stream().mapToInt(String::length).sum();
        System.out.println("Letters: " + letters);
    }
}
