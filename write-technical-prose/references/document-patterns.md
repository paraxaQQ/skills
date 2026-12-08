# Document patterns

Read only the section that matches the target document.

## Error messages

Use this order:

1. State what failed.
2. State the cause when it is known.
3. Give a corrective action that the reader can execute.

Do not use apology filler. Do not claim a cause that the program cannot know.
Keep quoted upstream errors exact.

## Runbooks

Use this unit for each step:

1. Required condition or prerequisite.
2. One command or action.
3. Expected observable result.
4. Recovery action when the expected result does not occur.

Put destructive warnings before their commands. State the exact target and
scope of every destructive command.

## Incident reports

Use this order:

1. Exact time window.
2. Measured user or system impact.
3. Confirmed cause, or an explicit statement that the cause is unknown.
4. Recovery action and completion time.
5. Remaining uncertainty or follow-up work.

Separate observations, confirmed causes, and inference. Do not convert an
estimate into a measurement.

## Security findings

Use this order:

1. The detected condition.
2. The evidence.
3. The bounded security consequence.
4. The condition required for exploitation.
5. What the evidence does not prove.
6. The corrective action.

Use `risk indicator` rather than `vulnerability` when exploitability is not
established. Preserve severity labels and rule identifiers.

## Breaking release notes

Use this order:

1. The required user action.
2. The behavior that changed.
3. The consequence if the user does not act.
4. The first version that contains the change.

Do not call a change breaking unless the compatibility contract changed.
