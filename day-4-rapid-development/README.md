# Day 4: Rapid Application Development

**Time:** 30 minutes  
**Objective:** Build complete applications using AI-accelerated development

## Project: Task Management API

**Requirements:**
- CRUD operations for tasks
- Priority levels (Low, Medium, High)
- Status tracking (Pending, In Progress, Completed)
- Due date management
- RESTful API with JSON responses
- Input validation and error handling
- SQLite persistence

## AI Development Prompts

### Architecture Planning Prompt
```
Design a Task Management API with these requirements:

[LIST REQUIREMENTS]

1. Technology stack recommendation
2. Project structure (files/folders)
3. API endpoints design
4. Database schema
5. Implementation sequence
6. Time estimates per phase

Focus on rapid development with production quality.
```

### Code Generation Prompt
```
Generate complete Flask/FastAPI application:

1. Main app with configuration
2. Task model with SQLAlchemy
3. CRUD API endpoints
4. Input validation and error handling
5. Database setup and migrations
6. Requirements.txt

Provide production-ready code with proper structure.
```

### Enhancement Prompt
```
Enhance this Task Management API:

[CODE]

1. Token-based authentication
2. Query filtering and sorting
3. Pagination for large datasets
4. API documentation generation
5. Performance optimization

Integrate cleanly with existing structure.
```

### Testing Strategy Prompt
```
Create comprehensive tests for this API:

[CODE]

1. Unit tests for individual functions
2. Integration tests for endpoints
3. Edge cases and error conditions
4. Basic performance testing

Use pytest with ready-to-run test code.
```

**Deliverable:**
- Complete Task Management API
- Test suite with good coverage
- API documentation
- Deployment configuration