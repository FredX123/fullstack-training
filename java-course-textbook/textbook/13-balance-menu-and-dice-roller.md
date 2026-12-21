<a id="chapter-13"></a>

# Chapter 13 — Building programs from smaller methods

<!-- BEGIN classroom -->
[Previous: Methods, overloads, and scope](12-methods-overloading-and-scope.md) · [Course index](../README.md) · [Next: Arrays, input, and linear search](14-arrays-input-and-linear-search.md)

[Topics](#topics-and-examples) · [Examples](#example-balancemenu) · **[Student worksheet](../exercises/13-balance-menu-and-dice-roller-practice.md)** · [Recap](#recap-and-next-steps)

<a id="prepare-13"></a>
**Prerequisites:** The student can define and call small methods with returned results.

**Prepare for this chapter:**

- Open [BalanceMenu.java](../examples/13-balance-menu-and-dice-roller/BalanceMenu.java) and [DiceReport.java](../examples/13-balance-menu-and-dice-roller/DiceReport.java); prepare show, deposit 25, withdraw 40, withdraw 999 and quit.
- Keep a balance trace. Use integer play tokens rather than designing a real banking system.

**Prediction question:** “Should a rejected withdrawal of 999 change the balance?”

<a id="route-13"></a>
## Topics and examples

- [Plan behavior before writing a menu](#plan-behavior-before-writing-a-menu)
- [Assign a responsibility to each method](#assign-a-responsibility-to-each-method)
- [Separate random generation from presentation](#separate-random-generation-from-presentation)

| Example | Code and output on this page | Source |
| --- | --- | --- |
| BalanceMenu | [View example](#example-balancemenu) | [Open source](../examples/13-balance-menu-and-dice-roller/BalanceMenu.java) |
| DiceReport | [View example](#example-dicereport) | [Open source](../examples/13-balance-menu-and-dice-roller/DiceReport.java) |

**Demonstration focus:** Predict each menu transition. Discuss random generation, picture formatting and summation separately; test an invalid dice count.
<!-- END classroom -->

<!-- BEGIN overview -->
<details>
<summary>Learning goals and video timestamps (expand for preparation or follow-along)</summary>

**Video:** 04:30:57–05:03:26 · **Study:** about 150 minutes, excluding exercises.

**Prerequisites:** Chapter 12. **Java baseline:** 21.

**Learning goals:**

- Course project: banking; original educational balance-menu companion.
- Separating input, calculations, and display.
- Course project: dice roller; original dice-report companion.
- Tracing state changes and testing deterministic logic.

**Watch alongside:**

- [04:30:57 — banking program](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=16257s), [matching section](#plan-behavior-before-writing-a-menu).
- [04:51:26 — dice roller program](https://www.youtube.com/watch?v=xTtL8E4LzTQ&t=17486s), [matching section](#separate-random-generation-from-presentation).

Additional reference details and testing techniques are author supplements, not claimed instructor quotations.

</details>
<!-- END overview -->

<a id="teach-13"></a>

<!-- BEGIN lesson-body -->
<a id="video-29"></a>
<a id="topic-13-01"></a>
## Plan behavior before writing a menu

The course's banking program combines input, conditions, loops, and methods. Our original companion manages whole play tokens. It is an educational balance model, with no accounts, persistence, security, interest, or currency rounding. That smaller domain lets you focus on state transitions without presenting a classroom menu as a banking system.

Write the supported actions first: show the balance, deposit a positive amount, withdraw an available positive amount, and quit. Then decide what each action may change. Showing a balance must not modify it. A rejected withdrawal must leave it unchanged. Quitting should end the loop. These statements are testable requirements, not merely a list of features.

<!-- BEGIN example:13-balance-menu-and-dice-roller/BalanceMenu.java -->
<a id="examples-13"></a>

<a id="example-13-balancemenu"></a>

### Example: BalanceMenu

**Complete runnable example:** [BalanceMenu.java](../examples/13-balance-menu-and-dice-roller/BalanceMenu.java)

```java
import java.util.Scanner;

public class BalanceMenu {
    static int deposit(int balance, int amount) {
        return balance + amount;
    }

    static int withdraw(int balance, int amount) {
        return balance - amount;
    }

    public static void main(String[] args) {
        int balance = 100;
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Commands: show, deposit N, withdraw N, quit");
            boolean running = true;
            while (running && input.hasNext()) {
                String command = input.next();
                switch (command) {
                    case "show" -> System.out.println("Balance: " + balance);
                    case "deposit", "withdraw" -> {
                        if (!input.hasNextInt()) {
                            System.out.println("Amount must be an integer");
                            if (input.hasNextLine()) {
                                input.nextLine();
                            }
                            continue;
                        }
                        int amount = input.nextInt();
                        if (amount <= 0) {
                            System.out.println("Amount must be positive");
                        } else if (command.equals("withdraw") && amount > balance) {
                            System.out.println("Insufficient tokens");
                        } else if (command.equals("deposit") && amount > Integer.MAX_VALUE - balance) {
                            System.out.println("Balance limit reached");
                        } else {
                            balance = command.equals("deposit")
                                    ? deposit(balance, amount) : withdraw(balance, amount);
                            System.out.println("Balance: " + balance);
                        }
                    }
                    case "quit" -> running = false;
                    default -> System.out.println("Unknown command");
                }
            }
            System.out.println("Goodbye");
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/13-balance-menu-and-dice-roller/BalanceMenu.java
java -cp .java-build BalanceMenu
```

Supply these input lines in order:

```text
show
deposit 25
withdraw 40
withdraw 999
deposit -2
deposit abc
show
quit
```

Expected standard output (not including terminal echoes of typed input):

```text
Commands: show, deposit N, withdraw N, quit
Balance: 100
Balance: 125
Balance: 85
Insufficient tokens
Amount must be positive
Amount must be an integer
Balance: 85
Goodbye
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:13-balance-menu-and-dice-roller/BalanceMenu.java -->

`main` owns the scanner, current balance, and menu loop. `deposit` and `withdraw` express the arithmetic after validation has established their preconditions. Because an int is passed by value, calling `deposit(balance, amount)` alone would not update the caller. The returned value must be assigned back to `balance`.

The loop checks `input.hasNext()` so EOF ends normally. For amount commands, `hasNextInt()` avoids blindly reading malformed numeric input. If a bad token is present, `nextLine()` consumes the rest of that command line before retrying. This is a recovery policy: commands containing an invalid amount do not partially execute. Unknown words report an unknown command. The simple token-based interface does not enforce one command per line for otherwise valid tokens; a stricter line parser is a useful later variation.

Validation protects the state before mutation. A positive withdrawal larger than the balance is rejected. A deposit larger than `Integer.MAX_VALUE - balance` is rejected before adding, avoiding integer overflow in this nonnegative-balance model. Checking `balance + amount > Integer.MAX_VALUE` after adding would be too late because the addition itself could overflow.

```mermaid
flowchart TD
    R[Read command] --> Q{quit?}
    Q -->|Yes| E[Exit]
    Q -->|No| V[Validate command and amount]
    V --> A{Accepted?}
    A -->|No| M[Report reason; preserve balance]
    A -->|Yes| U[Compute and assign new balance]
    M --> R
    U --> R
```

The automated demonstration includes successful actions followed by insufficient funds, a negative amount, malformed text, and a final show. That final show verifies that rejection did not corrupt the earlier valid balance. Testing only the printed error message would miss a program that reports rejection but changes state anyway.

<a id="topic-13-02"></a>
## Assign a responsibility to each method

| Responsibility | Where it belongs here | Reason |
| --- | --- | --- |
| Read a command | Main/menu coordinator | Owns the input resource |
| Decide whether amount is acceptable | Explicit branch before mutation | Keeps the state transition visible |
| Calculate new balance | Small arithmetic method | Easy to predict and test |
| Display feedback | Main/menu coordinator | Calculation does not depend on console formatting |

For a larger program, validation could live inside a balance object or service so no caller can bypass it. That refinement belongs after learning encapsulation. Do not add classes merely because a diagram of a large application has them; use the simplest structure that enforces the current contract.

<a id="video-30"></a>
<a id="topic-13-03"></a>
## Separate random generation from presentation

The dice roller practices the same decomposition with a different problem. A user requests a bounded count of dice, each die produces a value one through six, a picture represents that value, and the total sums the results. These are separate operations, so a picture-formatting change should not alter the random bounds.

<!-- BEGIN example:13-balance-menu-and-dice-roller/DiceReport.java -->
<a id="example-13-dicereport"></a>

### Example: DiceReport

**Complete runnable example:** [DiceReport.java](../examples/13-balance-menu-and-dice-roller/DiceReport.java)

```java
import java.util.Random;
import java.util.Scanner;

public class DiceReport {
    static int roll(Random random) {
        return random.nextInt(1, 7);
    }

    static String picture(int face) {
        return switch (face) {
            case 1 -> "[ . ]";
            case 2 -> "[ : ]";
            case 3 -> "[: .]";
            case 4 -> "[:: ]";
            case 5 -> "[::.]";
            case 6 -> "[:::]";
            default -> "[ ? ]";
        };
    }

    public static void main(String[] args) {
        try (Scanner input = new Scanner(System.in)) {
            System.out.println("Number of dice (1..20):");
            int count = input.nextInt();
            if (count < 1 || count > 20) {
                System.out.println("Invalid dice count");
                return;
            }
            Random random = new Random(42);
            int total = 0;
            for (int i = 0; i < count; i++) {
                int face = roll(random);
                total += face;
                System.out.println(face + " " + picture(face));
            }
            System.out.println("Total: " + total);
        }
    }
}
```

Run from the `java-course-textbook` project directory (PowerShell or macOS terminal):

```text
javac --release 21 -encoding UTF-8 -d .java-build examples/13-balance-menu-and-dice-roller/DiceReport.java
java -cp .java-build DiceReport
```

Supply these input lines in order:

```text
3
```

Expected standard output (not including terminal echoes of typed input):

```text
Number of dice (1..20):
3 [: .]
4 [:: ]
1 [ . ]
Total: 8
```

[Back to this page's teaching navigation](#topics-and-examples)
<!-- END example:13-balance-menu-and-dice-roller/DiceReport.java -->

`roll(Random random)` uses a caller-supplied generator, which makes ownership clear and avoids resetting the sequence on every roll. `picture(int face)` is deterministic: a face has the same picture every time. The loop coordinates them and accumulates the total. The ASCII pictures are intentionally simple; interpreting them as pips is a display convention rather than another random operation.

The count is limited to one through twenty to keep the demonstration readable. Its valid total lies between count and six times count. That property provides a check independent of any seeded sequence. A fixed seed supplies a reproducible sample, while the range property checks the model more generally. Neither proves a generator is suitable for security or gambling applications.
<!-- END lesson-body -->

<!-- BEGIN practice -->
<a id="practice-13"></a>
## Student practice

**[Open the student worksheet](../exercises/13-balance-menu-and-dice-roller-practice.md)**

The worksheet contains three beginner tasks, two intermediate tasks, one challenge and discussion prompts. Use its section links to choose a stage.
<!-- END practice -->

<a id="recap-13"></a>
## Recap and next steps

Small programs become manageable when each operation has a clear role and each mutation follows validation. Common mistakes include failing to assign a returned balance, changing state before rejecting an action, reading a bad token repeatedly, and creating a new seeded generator inside every roll.

Interview questions include “Why is printing separate from calculation?” and “How would you test that an invalid withdrawal preserves state?” Check that you can explain each method's inputs and outputs, trace a full menu session, and change the dice picture without affecting totals. Add a transaction count only after defining whether rejected commands should count.

<!-- BEGIN navigation -->
[Course index](../README.md) · [Student worksheet](../exercises/13-balance-menu-and-dice-roller-practice.md) · [Back to top](#chapter-13--building-programs-from-smaller-methods) · [Next: Arrays, input, and linear search](14-arrays-input-and-linear-search.md)
<!-- END navigation -->
