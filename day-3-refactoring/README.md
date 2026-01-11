# Day 3: Code Refactoring

**Time:** 30 minutes  
**Objective:** Master AI-guided refactoring techniques

## Exercise

Refactor the provided legacy system using AI assistance while preserving functionality.

**Process:**
1. Run `python legacy_system.py` to understand functionality
2. Use AI prompts to analyze code quality
3. Apply systematic improvements
4. Validate identical behavior

## AI Refactoring Prompts

### Code Quality Analysis Prompt
```
Analyze this legacy code for refactoring:

[CODE]

1. Structure and organization issues
2. Naming convention problems
3. Error handling gaps
4. Performance bottlenecks
5. Maintainability concerns
6. Missing modern practices

Provide prioritized, actionable recommendations.
```

### Refactoring Strategy Prompt
```
Create a refactoring plan for this code:

[CODE]

1. Preserve functionality completely
2. Improve structure and organization
3. Enhance readability and naming
4. Apply modern Python practices
5. Reduce complexity

Provide step-by-step implementation instructions.
```

### Function Extraction Prompt
```
Identify extractable functions in this code:

[CODE]

For each extraction:
1. Function name and purpose
2. Input parameters
3. Return value
4. Justification for extraction

Provide refactored code with clean function signatures.
```

### Error Handling Enhancement Prompt
```
Improve error handling in this code:

[CODE]

1. Specific exceptions to catch
2. Meaningful error messages
3. Recovery strategies
4. Appropriate logging

Maintain original functionality while adding robustness.
```

**Deliverable:** 
- `refactored_system.py` - Improved version
- `refactoring_notes.md` - Changes and rationale