import java.time.Clock;
import java.time.Instant;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.LocalTime;
import java.time.ZoneOffset;
import java.time.format.DateTimeFormatter;

public class DateReport {
    public static void main(String[] args) {
        Clock clock = Clock.fixed(Instant.parse("2026-11-14T15:30:00Z"), ZoneOffset.UTC);
        LocalDate date = LocalDate.now(clock);
        LocalTime time = LocalTime.now(clock);
        LocalDateTime opening = date.plusDays(1).atTime(10, 0);
        System.out.println("Date: " + date);
        System.out.println("Time: " + time);
        System.out.println("Opening: " + opening.format(DateTimeFormatter.ofPattern("uuuu-MM-dd HH:mm")));
        System.out.println("Instant: " + clock.instant());
        System.out.println("Tomorrow follows today: " + opening.toLocalDate().isAfter(date));
    }
}
