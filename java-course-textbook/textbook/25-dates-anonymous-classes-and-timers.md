<a id="chapter-25"></a>

# Chapter 25 — Dates, anonymous classes, and scheduled tasks

<!-- BEGIN classroom -->
[Previous: File-backed games and desktop audio](24-audio-player-and-word-game.md) · [Course index](../README.md) · [Next: Generic types, maps, and enums](26-generics-maps-and-enums.md)

[Topics](#topics-and-examples) · [Examples](#example-datereport) · **[Student worksheet](../exercises/25-dates-anonymous-classes-and-timers-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-25"></a>
**Prerequisites:** Review interfaces, local behavior and the need to end tasks explicitly.

**Prepare for this chapter:**

- Open [DateReport.java](../examples/25-dates-anonymous-classes-and-timers/DateReport.java) and [Countdown.java](../examples/25-dates-anonymous-classes-and-timers/Countdown.java) with the fixed UTC Clock.
- Try countdown argument 10 first and confirm the process exits after Done; use the default seconds only when useful.

**Prediction question:** “Why can Timer keep printing after main returns? What happens without cancel?”

<a id="route-25"></a>
## Topics and examples

- [Choose a time type with the right meaning](#choose-a-time-type-with-the-right-meaning)
- [Supply one-off behavior with an anonymous class](#supply-one-off-behavior-with-an-anonymous-class)
- [A Timer owns a scheduling thread](#a-timer-owns-a-scheduling-thread)
- [Build a finite countdown](#build-a-finite-countdown)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| DateReport | [View example](#example-datereport) | [Open source](../examples/25-dates-anonymous-classes-and-timers/DateReport.java) |
| Countdown | [View example](#example-countdown) | [Open source](../examples/25-dates-anonymous-classes-and-timers/Countdown.java) |

**Demonstration focus:** Compare local date/time with Instant, then inspect the anonymous task counter and cancellation point. Do not grade exact millisecond timing.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 10:11:42–10:38:16 · **Study:** about 120 minutes, excluding exercises.

**Prerequisites:** Chapter 24. **Java baseline:** 21.

**Learning goals:**

- LocalDate, LocalTime, LocalDateTime, Instant, and formatting.
- Anonymous subclasses and one-off behavior.
- Timer and TimerTask scheduling and cancellation.
- Course project: countdown timer; original short countdown companion.
- Clock control for repeatable examples (supplement).

**Watch alongside:**

- [10:11:42 — dates & times](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=36702s), [matching section](#choose-a-time-type-with-the-right-meaning).
- [10:20:24 — anonymous classes 🕵️‍♂️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=37224s), [matching section](#supply-one-off-behavior-with-an-anonymous-class).
- [10:25:23 — timertasks ⏲️](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=37523s), [matching section](#a-timer-owns-a-scheduling-thread).
- [10:31:45 — countdown timer](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=37905s), [matching section](#build-a-finite-countdown).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-25"></a>

<!-- BEGIN lesson-body -->
<a id="video-62"></a>
<a id="topic-25-01"></a>
## Choose a time type with the right meaning

A date, a local clock reading, and a moment on a global timeline are different kinds of information. LocalDate represents a calendar date without a time or zone. LocalTime represents a time of day. LocalDateTime combines date and time but still lacks a zone. Instant represents a point on the timeline. ZonedDateTime connects local calendar information to a named time zone and offset rules.

Use LocalDate for a birthday or an exhibition date, not Instant merely because it sounds more precise. Use an instant for an event recorded globally. A local alarm needs a rule connecting the requested local time to a date and zone before it becomes an instant. Simply appending a `Z` to a local time string does not perform that conversion.

<!-- BEGIN example:25-dates-anonymous-classes-and-timers/DateReport.java -->
<a id="examples-25"></a>

<a id="example-25-datereport"></a>

### Example: DateReport

**Complete runnable example:** [DateReport.java](../examples/25-dates-anonymous-classes-and-timers/DateReport.java)

```java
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
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/25-dates-anonymous-classes-and-timers/DateReport.java
java -cp .java-build DateReport
```

Expected standard output (not including terminal echoes of typed input):

```text
Date: 2026-11-14
Time: 15:30
Opening: 2026-11-15 10:00
Instant: 2026-11-14T15:30:00Z
Tomorrow follows today: true
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:25-dates-anonymous-classes-and-timers/DateReport.java -->

The fixed Clock is a supplemental testing technique. Without it, calls to now would change with the machine's date, time, and zone. Passing a clock lets the example use the same instant and UTC zone every run. The ordinary interactive application can use `Clock.systemDefaultZone()` instead. Injection here is only an argument to an API; no framework is required.

Java time objects used here are immutable. `date.plusDays(1)` returns a new date; it does not modify the original. DateTimeFormatter separates representation from the temporal value. The pattern uses `uuuu` for a proleptic year and `HH` for a 24-hour clock. Case matters: `MM` is month and `mm` is minute. Prefer ISO forms when custom formatting is unnecessary.

| Type | Contains date? | Contains time? | Identifies a timeline moment by itself? |
| --- | --- | --- | --- |
| LocalDate | Yes | No | No |
| LocalTime | No | Yes | No |
| LocalDateTime | Yes | Yes | No |
| Instant | Timeline-based | Timeline-based | Yes |
| ZonedDateTime | Yes | Yes | Yes, with resolved zone rules |

<a id="video-63"></a>
<a id="topic-25-02"></a>
## Supply one-off behavior with an anonymous class

An anonymous class expression creates an instance of a subclass or implementation without naming that new class in a separate declaration. `new TimerTask() { ... }` both provides the required run implementation and creates the task object. It is convenient when a particular behavior has one local use and a separate reusable type would add little clarity.

The anonymous countdown task below has its own `remaining` field. A captured local variable from the enclosing method must be final or effectively final; it cannot be reassigned after capture. The `timer` local is effectively final because its reference is never reassigned, even though calling `timer.cancel()` changes the timer's state.

An anonymous class is not the same as a lambda. A lambda implements a functional interface's function, while an anonymous class can subclass an abstract class such as TimerTask and declare fields and methods. Lambda examples are supplemental because the mapped course does not contain a dedicated lambda lesson.

<a id="video-64"></a>
<a id="topic-25-03"></a>
## A Timer owns a scheduling thread

Timer schedules TimerTask objects for later or repeated execution. Tasks on a given Timer run sequentially on its one task thread, so a long-running task delays other tasks on the same timer. Scheduling is not a real-time guarantee. A requested period is a scheduling instruction, not proof that every callback begins at an exact physical instant.

A default Timer uses a non-daemon thread, which can keep the JVM alive after main returns. Cancel it when finished. Cancelling one task is different from shutting down the whole timer. TimerTask instances are single-use scheduling objects; create a new task rather than trying to reschedule one that has completed or been cancelled.

<a id="video-65"></a>
<a id="topic-25-04"></a>
## Build a finite countdown

<!-- BEGIN example:25-dates-anonymous-classes-and-timers/Countdown.java -->
<a id="example-25-countdown"></a>

### Example: Countdown

**Complete runnable example:** [Countdown.java](../examples/25-dates-anonymous-classes-and-timers/Countdown.java)

```java
import java.util.Timer;
import java.util.TimerTask;

public class Countdown {
    public static void main(String[] args) {
        long period = args.length == 0 ? 1000 : Long.parseLong(args[0]);
        if (period < 10 || period > 1000) {
            System.out.println("Period must be 10..1000 ms");
            return;
        }
        Timer timer = new Timer("countdown");
        TimerTask task = new TimerTask() {
            private int remaining = 3;
            @Override
            public void run() {
                if (remaining == 0) {
                    System.out.println("Done");
                    timer.cancel();
                } else {
                    System.out.println(remaining);
                    remaining--;
                }
            }
        };
        timer.schedule(task, 0, period);
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/25-dates-anonymous-classes-and-timers/Countdown.java
java -cp .java-build Countdown 10
```

Expected standard output (not including terminal echoes of typed input):

```text
3
2
1
Done
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:25-dates-anonymous-classes-and-timers/Countdown.java -->

The task prints three, two, and one on successive runs, then prints Done and cancels the timer. The first scheduled execution has zero delay. Subsequent scheduling uses the supplied period, defaulting to one second. Automated checks use ten milliseconds to keep validation quick, but verify order and shutdown rather than precise elapsed timing.

`remaining--` belongs to the task's repeated state. Only that task thread changes it in this example, so no second thread reads an unsynchronized counter. The main method returns after scheduling, and the timer's non-daemon thread carries out the remaining work. The final cancellation makes the process terminate. Removing cancellation is an instructive defect because it can leave a seemingly finished console program alive.

For new application designs needing multiple workers or more robust scheduling policies, ScheduledExecutorService is a supplemental alternative. The course's Timer example remains useful for understanding a scheduled callback and its lifecycle. Do not introduce executor architecture merely to print four lines.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-25"></a>
## Student practice

**[Open the student worksheet](../exercises/25-dates-anonymous-classes-and-timers-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-25"></a>
## Recap and next steps

Time types encode different meanings, a Clock makes now testable, anonymous classes supply local behavior, and scheduled tasks need explicit shutdown. Common mistakes include treating LocalDateTime as a globally unambiguous instant, ignoring immutable return values, mixing month/minute patterns, and leaving a Timer alive. Interview questions include “What does LocalTime omit?” and “Why does main returning not necessarily end this program?”

Check that you can explain the fixed output, trace all four callbacks, and identify which object owns the repeated counter. The [Timer API](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Timer.html) documents its single-thread and cancellation behavior. Modify the start count while preserving a finite shutdown path.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/25-dates-anonymous-classes-and-timers-practice.md) · [Back to top](#chapter-25--dates-anonymous-classes-and-scheduled-tasks) · [Next: Generic types, maps, and enums](26-generics-maps-and-enums.md)
<!-- END navigation -->
