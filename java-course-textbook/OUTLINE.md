# Approved Java textbook outline

Approved November 14, 2026. The user's later instruction changes the deliverables from PDF to **Markdown**.

All 71 course segments remain mapped, with Java 21 as the example baseline. Page estimates no longer apply.

See [the complete book](output/Java_Course_Complete_Textbook.md), [quick reference](output/Java_Quick_Reference.md), and [format decision](source/FORMAT_DECISION.md).

## 01. Your first Java program

Video: 00:00:00–00:10:58. Prerequisites: Basic file and folder use. Study: approximately 60 minutes, excluding exercises.

[Preparation and teaching entry](textbook/01-your-first-java-program.md) · [Student practice](exercises/01-your-first-java-program-practice.md)

- What source code, bytecode, the JVM, and the JDK do.
- Installing a JDK and using IntelliJ IDEA.
- The class, main method, statements, comments, and printing.
- Compiling and running from Windows and macOS terminals (supplement).

Original examples: Print a three-line visitor welcome card.

Visuals: Source file to compiler to bytecode to JVM; JDK/runtime relationship.

## 02. Values, types, and variables

Video: 00:10:58–00:31:30. Prerequisites: Chapter 1. Study: approximately 75 minutes, excluding exercises.

[Preparation and teaching entry](textbook/02-values-types-and-variables.md) · [Student practice](exercises/02-values-types-and-variables-practice.md)

- Declaration, initialization, assignment, and naming.
- int, double, char, boolean, and String.
- Primitive values and references.
- All eight primitive types and conversions (supplement).

Original examples: Describe a community workshop registration.

Visuals: Primitive value versus object reference.

## 03. Console input and a story generator

Video: 00:31:30–00:54:08. Prerequisites: Chapters 1–2. Study: approximately 90 minutes, excluding exercises.

[Preparation and teaching entry](textbook/03-console-input-and-story-generator.md) · [Student practice](exercises/03-console-input-and-story-generator-practice.md)

- Importing and creating a Scanner.
- Tokens, whole lines, and the newline trap.
- Planning a small interactive program.
- Course project: Mad Libs; original story generator companion.

Original examples: Read a visitor name and age; Generate a short space-travel story.

Visuals: Input, processing, output flow.

## 04. Arithmetic and shopping totals

Video: 00:54:08–01:09:00. Prerequisites: Chapter 3. Study: approximately 75 minutes, excluding exercises.

[Preparation and teaching entry](textbook/04-arithmetic-and-shopping-totals.md) · [Student practice](exercises/04-arithmetic-and-shopping-totals-practice.md)

- Arithmetic operators, remainder, and integer division.
- Assignment operators, increment, and evaluation order.
- Operator precedence and deliberate parentheses.
- Course project: shopping cart; original ticket-order calculator.

Original examples: Calculate quantities, totals, and remaining seats.

Visuals: Arithmetic trace table.

## 05. Decisions and random values

Video: 01:09:00–01:27:28. Prerequisites: Chapter 4. Study: approximately 75 minutes, excluding exercises.

[Preparation and teaching entry](textbook/05-decisions-and-random-values.md) · [Student practice](exercises/05-decisions-and-random-values-practice.md)

- Boolean conditions, comparisons, if, else if, and else.
- Exclusive branches and boundary values.
- Random values and inclusive/exclusive bounds.
- Repeatable random demonstrations (supplement).

Original examples: Choose an admission category; Simulate a numbered prize draw.

Visuals: Decision flowchart; random-bound comparison table.

## 06. Math utilities, formatted output, and growth calculations

Video: 01:27:28–02:03:47. Prerequisites: Chapter 5. Study: approximately 120 minutes, excluding exercises.

[Preparation and teaching entry](textbook/06-math-formatting-and-growth.md) · [Student practice](exercises/06-math-formatting-and-growth-practice.md)

- Math constants and numerical methods.
- printf placeholders, precision, width, and alignment.
- Course project: compound interest; original savings-growth model.
- Floating-point limits, explicit locale, and educational money examples (supplement).

Original examples: Compute the length of a ramp; Print an aligned measurement report; Calculate growth from supplied inputs.

Visuals: Format-specifier table; formula-to-code mapping.

## 07. Nested decisions and working with text

Video: 02:03:47–02:27:00. Prerequisites: Chapter 6. Study: approximately 105 minutes, excluding exercises.

[Preparation and teaching entry](textbook/07-nested-decisions-and-strings.md) · [Student practice](exercises/07-nested-decisions-and-strings-practice.md)

- Nested conditions and readable alternatives.
- String length, characters, case conversion, trimming, and equality.
- Finding text and taking substrings.
- Index boundaries, immutable strings, and missing delimiters.

Original examples: Apply two independent visitor discounts; Split a deliberately simple contact label.

Visuals: String index strip; equals versus identity comparison.

## 08. Conversions and conditional expressions

Video: 02:27:00–02:49:05. Prerequisites: Chapter 7. Study: approximately 90 minutes, excluding exercises.

[Preparation and teaching entry](textbook/08-conversions-and-conditional-expressions.md) · [Student practice](exercises/08-conversions-and-conditional-expressions-practice.md)

- Course project: weight converter; original distance converter companion.
- The conditional operator as an expression.
- Course project: temperature converter; original unit-conversion companion.
- Formula direction, validation, and boundary checks.

Original examples: Convert between kilometres and miles; Convert Celsius and Fahrenheit with explicit formulas.

Visuals: Conversion-direction table; conditional-expression trace.

## 09. Switches, calculators, and combined conditions

Video: 02:49:05–03:21:23. Prerequisites: Chapter 8. Study: approximately 105 minutes, excluding exercises.

[Preparation and teaching entry](textbook/09-switches-calculator-and-logic.md) · [Student practice](exercises/09-switches-calculator-and-logic-practice.md)

- Arrow switch rules and traditional fall-through.
- Course project: calculator; original four-operation calculator.
- Logical AND, OR, NOT, and short-circuit evaluation.
- Division by zero, unsupported operations, and meaningful errors.

Original examples: Choose a delivery option; Evaluate an arithmetic operation; Check an allowed temperature interval.

Visuals: Truth tables; statement versus expression comparison.

## 10. While loops and a guessing game

Video: 03:21:23–03:43:33. Prerequisites: Chapter 9. Study: approximately 90 minutes, excluding exercises.

[Preparation and teaching entry](textbook/10-while-loops-and-guessing-game.md) · [Student practice](exercises/10-while-loops-and-guessing-game-practice.md)

- Loop conditions, changing state, and termination.
- while versus do-while.
- Course project: number guessing; original bounded guessing companion.
- Attempts, feedback, and invalid choices.

Original examples: Repeat a prompt until a valid range is entered; Run a number-guessing round.

Visuals: Pre-test and post-test loop flowcharts.

## 11. Counted loops and nested repetition

Video: 03:43:33–04:04:27. Prerequisites: Chapter 10. Study: approximately 90 minutes, excluding exercises.

[Preparation and teaching entry](textbook/11-for-loops-and-nested-repetition.md) · [Student practice](exercises/11-for-loops-and-nested-repetition-practice.md)

- for initialization, test, and update.
- break and continue.
- Nested loops and row/column reasoning.
- Off-by-one errors and hand tracing.

Original examples: Print numbered seats; Draw a rectangle of characters.

Visuals: Iteration trace; row/column grid.

## 12. Methods, overloads, and scope

Video: 04:04:27–04:30:57. Prerequisites: Chapter 11. Study: approximately 120 minutes, excluding exercises.

[Preparation and teaching entry](textbook/12-methods-overloading-and-scope.md) · [Student practice](exercises/12-methods-overloading-and-scope-practice.md)

- Parameters, arguments, return values, and void.
- Method signatures and overload selection.
- Local, block, instance, and static scope.
- Pass-by-value and method contracts (supplement).

Original examples: Extract reusable perimeter calculations; Compare overloaded receipt-formatting methods.

Visuals: Call-frame diagram; overload versus override preview.

## 13. Building programs from smaller methods

Video: 04:30:57–05:03:26. Prerequisites: Chapter 12. Study: approximately 150 minutes, excluding exercises.

[Preparation and teaching entry](textbook/13-balance-menu-and-dice-roller.md) · [Student practice](exercises/13-balance-menu-and-dice-roller-practice.md)

- Course project: banking; original educational balance-menu companion.
- Separating input, calculations, and display.
- Course project: dice roller; original dice-report companion.
- Tracing state changes and testing deterministic logic.

Original examples: A menu that displays and adjusts an integer token balance; Roll dice and produce a text summary.

Visuals: Menu control flow; method responsibility table.

## 14. Arrays, input, and linear search

Video: 05:03:26–05:28:07. Prerequisites: Chapter 13. Study: approximately 105 minutes, excluding exercises.

[Preparation and teaching entry](textbook/14-arrays-input-and-linear-search.md) · [Student practice](exercises/14-arrays-input-and-linear-search-practice.md)

- Creating fixed-size arrays and reading length.
- Indexed and enhanced-for traversal.
- Filling arrays from input.
- Linear search, absent values, and empty arrays.

Original examples: Store and search workshop names.

Visuals: Array indices and references; search trace.

## 15. Varargs, two-dimensional arrays, and quizzes

Video: 05:28:07–05:59:14. Prerequisites: Chapter 14. Study: approximately 120 minutes, excluding exercises.

[Preparation and teaching entry](textbook/15-varargs-2d-arrays-and-quiz.md) · [Student practice](exercises/15-varargs-2d-arrays-and-quiz-practice.md)

- Variable-length arguments and array-backed parameters.
- Arrays of arrays and rectangular or ragged data.
- Course project: quiz; original short science quiz.
- Keeping questions, options, and answers consistent.

Original examples: Total an arbitrary number of measurements; Present a small multiple-choice quiz.

Visuals: Two-dimensional array reference layout.

## 16. Games that combine methods, arrays, and decisions

Video: 05:59:14–06:41:47. Prerequisites: Chapter 15. Study: approximately 150 minutes, excluding exercises.

[Preparation and teaching entry](textbook/16-rock-paper-scissors-and-symbol-game.md) · [Student practice](exercises/16-rock-paper-scissors-and-symbol-game-practice.md)

- Course project: rock-paper-scissors; original companion game.
- Course project: slot machine; original symbol-match simulation.
- Representing state and writing a complete rule table.
- Separating random generation from outcome evaluation (supplement).

Original examples: Resolve rock-paper-scissors choices; Evaluate a symbol row using integer play tokens.

Visuals: Complete win/draw/loss table; game state flow.

## 17. Classes, objects, and construction

Video: 06:41:47–07:08:22. Prerequisites: Chapter 16. Study: approximately 120 minutes, excluding exercises.

[Preparation and teaching entry](textbook/17-classes-objects-and-constructors.md) · [Student practice](exercises/17-classes-objects-and-constructors-practice.md)

- Classes, fields, methods, and individual object state.
- Constructors and this.
- Overloaded constructors and consistent initialization.
- References, aliases, and null (supplement).

Original examples: Model two independent museum exhibits; Create registration objects through alternative constructors.

Visuals: Class versus instance; stack/heap conceptual model.

## 18. Object arrays and class-wide state

Video: 07:08:22–07:22:04. Prerequisites: Chapter 17. Study: approximately 90 minutes, excluding exercises.

[Preparation and teaching entry](textbook/18-object-arrays-and-static-members.md) · [Student practice](exercises/18-object-arrays-and-static-members-practice.md)

- Arrays containing references to objects.
- Traversing and modifying object state.
- Static fields and methods versus instance members.
- Null elements and the limits of shared mutable state.

Original examples: Store exhibits in an array; Count constructed visitor badges.

Visuals: Object-array references; class and instance state comparison.

## 19. Inheritance, super, overriding, and toString

Video: 07:22:04–07:51:58. Prerequisites: Chapter 18. Study: approximately 120 minutes, excluding exercises.

[Preparation and teaching entry](textbook/19-inheritance-super-and-overriding.md) · [Student practice](exercises/19-inheritance-super-and-overriding-practice.md)

- Is-a relationships and inherited behavior.
- Superclass construction with super.
- Overriding instance methods and using @Override.
- Object.toString and useful object descriptions.
- Inheritance versus composition trade-offs (supplement).

Original examples: Specialize a notification into email and screen messages.

Visuals: Inheritance hierarchy; constructor-call order.

## 20. Abstract classes, interfaces, and polymorphism

Video: 07:51:58–08:19:35. Prerequisites: Chapter 19. Study: approximately 120 minutes, excluding exercises.

[Preparation and teaching entry](textbook/20-abstraction-interfaces-and-polymorphism.md) · [Student practice](exercises/20-abstraction-interfaces-and-polymorphism-practice.md)

- Abstraction and abstract classes.
- Interface contracts and implementations.
- Reference types versus actual object types.
- Dynamic dispatch and runtime-selected behavior.
- Overloading versus overriding revisited.

Original examples: Render several shapes through a common contract; Choose a delivery strategy at runtime.

Visuals: Interface implementations and dynamic dispatch; feature comparison table.

## 21. Encapsulation and object relationships

Video: 08:19:35–08:45:17. Prerequisites: Chapter 20. Study: approximately 105 minutes, excluding exercises.

[Preparation and teaching entry](textbook/21-encapsulation-aggregation-and-composition.md) · [Student practice](exercises/21-encapsulation-aggregation-and-composition-practice.md)

- Private state and controlled operations.
- Getters, setters, validation, and invariants.
- Aggregation through independently created objects.
- Composition and ownership by design.
- Java reachability versus conceptual lifetime (supplement).

Original examples: Protect an exhibit's capacity; Build a catalogue from existing exhibits; Compose a projector from internal parts.

Visuals: Aggregation versus composition relationship diagram.

## 22. Wrappers and resizable lists

Video: 08:45:17–09:05:29. Prerequisites: Chapter 21. Study: approximately 90 minutes, excluding exercises.

[Preparation and teaching entry](textbook/22-wrapper-classes-and-arraylist.md) · [Student practice](exercises/22-wrapper-classes-and-arraylist-practice.md)

- Wrapper classes, boxing, unboxing, and parsing.
- ArrayList element types and resizing.
- Adding, replacing, finding, iterating, and removing.
- Arrays versus lists; null unboxing and removal overloads.

Original examples: Maintain a changing list of attendance counts.

Visuals: Array and ArrayList comparison; boxing flow.

## 23. Exceptions and text files

Video: 09:05:29–09:28:50. Prerequisites: Chapter 22. Study: approximately 120 minutes, excluding exercises.

[Preparation and teaching entry](textbook/23-exceptions-and-text-files.md) · [Student practice](exercises/23-exceptions-and-text-files-practice.md)

- Exception flow, specific catches, and finally.
- Checked and unchecked exceptions (supplement).
- Writing text and reading it line by line.
- Try-with-resources, paths, and explicit character encoding.
- Files and Path alternatives (supplement).

Original examples: Recover from malformed numeric input; Write and read a UTF-8 exhibit list.

Visuals: Normal and exceptional execution flow; I/O API comparison.

## 24. File-backed games and desktop audio

Video: 09:28:50–10:11:42. Prerequisites: Chapter 23. Study: approximately 150 minutes, excluding exercises.

[Preparation and teaching entry](textbook/24-audio-player-and-word-game.md) · [Student practice](exercises/24-audio-player-and-word-game-practice.md)

- Course project: music player; original WAV-control companion.
- Audio resources, Clip lifecycle, and environment requirements.
- Course project: hangman; original word-guessing companion.
- Reading a word list, tracking guesses, and ending a game.

Original examples: Play an openly generated sample tone; Run a word-guessing round using an included original word list.

Visuals: Audio resource lifecycle; word-game state transitions.

## 25. Dates, anonymous classes, and scheduled tasks

Video: 10:11:42–10:38:16. Prerequisites: Chapter 24. Study: approximately 120 minutes, excluding exercises.

[Preparation and teaching entry](textbook/25-dates-anonymous-classes-and-timers.md) · [Student practice](exercises/25-dates-anonymous-classes-and-timers-practice.md)

- LocalDate, LocalTime, LocalDateTime, Instant, and formatting.
- Anonymous subclasses and one-off behavior.
- Timer and TimerTask scheduling and cancellation.
- Course project: countdown timer; original short countdown companion.
- Clock control for repeatable examples (supplement).

Original examples: Format a fixed exhibition date; Run and cancel a short countdown.

Visuals: Local versus instant timeline; scheduled task lifecycle.

## 26. Generic types, maps, and enums

Video: 10:38:16–11:12:45. Prerequisites: Chapter 25. Study: approximately 135 minutes, excluding exercises.

[Preparation and teaching entry](textbook/26-generics-maps-and-enums.md) · [Student practice](exercises/26-generics-maps-and-enums-practice.md)

- Type parameters, arguments, and reusable typed containers.
- HashMap keys, values, replacement, and traversal.
- Absent entries, iteration order, and equality contracts.
- Enum constants, fields, methods, and switches.
- List, Set, and Map comparison; Set examples (supplement).

Original examples: Create a typed storage box; Count exhibit categories; Represent reservation states as an enum.

Visuals: Collections relationship and choice table; map key/value model.

## 27. Threads and concurrent work

Video: 11:12:45–11:31:02. Prerequisites: Chapter 26. Study: approximately 120 minutes, excluding exercises.

[Preparation and teaching entry](textbook/27-threads-and-concurrent-work.md) · [Student practice](exercises/27-threads-and-concurrent-work-practice.md)

- Thread and Runnable.
- Starting, sleeping, joining, and interruption.
- Concurrent work and nondeterministic output.
- Shared state, visibility, and a small safe example (supplement).
- Concurrency versus parallel execution.

Original examples: Run two independent short progress tasks with bounded lifetimes.

Visuals: Thread timelines; start versus direct run comparison.

## 28. Final project: a small alarm clock

Video: 11:31:02–12:00:00. Prerequisites: Chapters 23–27. Study: approximately 150 minutes, excluding exercises.

[Preparation and teaching entry](textbook/28-alarm-clock-project.md) · [Student practice](exercises/28-alarm-clock-project-practice.md)

- Course project: alarm clock; original companion implementation.
- Parse and validate a target time.
- Coordinate waiting, user control, and audio.
- Release resources and handle interruption.
- Deterministic time checks and manual audio verification (supplement).

Original examples: Build a small alarm with a controllable clock and optional generated tone.

Visuals: Alarm state machine; console, worker, and audio responsibilities.

## Source mapping

The complete 71-row clickable navigation table is near the beginning of the assembled textbook. Machine-readable mapping and caption coverage remain in source/coverage_report.json.

## Editable structure

```text
source/             metadata, captions, approved plan, coverage and validation reports
textbook/           preface, 28 chapters, standalone reference and quick reference
examples/           Java 21 sources and expected-output manifest
exercises/          28 worksheets, six exercises each
solutions/          instructor access instructions without answers
instructor-private/ ignored solutions, runnable checks and combined private key
scripts/            extraction, analysis, fixtures, Java checks and Markdown build/checks
output/             complete textbook and quick reference Markdown
```
