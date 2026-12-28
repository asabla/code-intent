# Java

Candidate checks. Example limits are project policy.

## Select the tools

1. Keep the existing formatter.
2. For a new setup, consider google-java-format.
3. Use the existing Maven or Gradle quality task.
4. Select compatible Checkstyle checks.

## Configure the checks

- JavaNCSS: Count non-commenting source statements in each method. Setting: 40 maximum, example only.
- CyclomaticComplexity: Check independent control-flow paths. Setting: 15 maximum, example only.
- EmptyLineSeparator: Check supported declaration spacing and excess blank lines. Setting: See the configuration example.
- Check the NCSS count on representative methods.
- Keep stricter existing limits.
- Check that the formatter and Checkstyle accept the same output.
- Do not treat the example values as research findings.

## Review the code

1. Check method responsibilities.
2. Check stream operations for separate stages.
3. Check lazy evaluation after each structural change.
4. Check exception handling and resource scope.

### What the checks miss

NCSS counts differ from Go and ESLint statement counts. EmptyLineSeparator does not identify unrelated operations inside a method.

## Alternative

PMD is another option. Its NcssCount and CognitiveComplexity rules can supply size and cognitive checks. Use the existing analysis path when possible.

## Configuration

Add these modules under the existing TreeWalker. For PMD, verify each reporting threshold before translating a maximum into a setting.

### Existing Checkstyle TreeWalker

```xml
<module name="JavaNCSS">
  <property name="methodMaximum" value="40"/>
</module>

<module name="CyclomaticComplexity">
  <property name="max" value="15"/>
</module>

<module name="EmptyLineSeparator">
  <property name="allowNoEmptyLineBetweenFields" value="true"/>
  <property name="allowMultipleEmptyLines" value="false"/>
  <property name="allowMultipleEmptyLinesInsideClassMembers" value="false"/>
</module>
```

## Check commands

```text
Run the existing formatter check.
Run the configured Checkstyle or PMD task.
Run the existing behavioral tests.
```
Use the repository wrapper. Confirm that a rule violation causes CI to fail. Keep the existing test task.

The examples are configuration fragments. The pinned tools determine which settings are supported.

## Sources

- google-java-format: https://github.com/google/google-java-format
- Checkstyle: JavaNCSS: https://checkstyle.sourceforge.io/checks/metrics/javancss.html
- Checkstyle: CyclomaticComplexity: https://checkstyle.sourceforge.io/checks/metrics/cyclomaticcomplexity.html
- Checkstyle: EmptyLineSeparator: https://checkstyle.sourceforge.io/checks/whitespace/emptylineseparator.html
- PMD: design rules (versioned reference): https://docs.pmd-code.org/pmd-doc-7.19.0/pmd_rules_java_design.html

Tool documentation was reviewed on 25 October 2026.
