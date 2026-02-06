"""
MCP Flutter Senior - Model Context Protocol Server
Provides senior Flutter developer expertise including best practices,
architecture patterns, deployment guides, and testing strategies.
"""

import asyncio
import logging
from pathlib import Path
from typing import Any

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import (
    Resource,
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
    Prompt,
    PromptMessage,
    GetPromptResult,
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("mcp-flutter-senior")

# Initialize MCP server
app = Server("mcp-flutter-senior")

# Resource paths
RESOURCES_DIR = Path(__file__).parent.parent / "resources"


def load_resource_content(filename: str) -> str:
    """Load content from a resource file."""
    try:
        file_path = RESOURCES_DIR / filename
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        logger.error(f"Error loading resource {filename}: {e}")
        return f"Error loading resource: {str(e)}"


@app.list_resources()
async def list_resources() -> list[Resource]:
    """List available Flutter expertise resources."""
    return [
        Resource(
            uri="flutter://best-practices",
            name="Flutter Best Practices",
            mimeType="text/markdown",
            description="Comprehensive guide on Flutter best practices including Clean Code, SOLID principles, state management, project structure, null safety, performance optimization, and accessibility.",
        ),
        Resource(
            uri="flutter://architecture",
            name="Flutter Architecture Patterns",
            mimeType="text/markdown",
            description="In-depth coverage of Flutter architecture patterns: Clean Architecture, MVVM, BLoC, Repository pattern, Dependency Injection, modularization, and Domain-Driven Design.",
        ),
        Resource(
            uri="flutter://design-system",
            name="Flutter Design System Guide",
            mimeType="text/markdown",
            description="Complete guide to building design systems in Flutter: design tokens (colors, typography, spacing), reusable components, composition patterns, theming, and component documentation best practices.",
        ),
        Resource(
            uri="flutter://deployment",
            name="Flutter Deployment Guide",
            mimeType="text/markdown",
            description="Complete deployment guide for Android (Play Store) and iOS (App Store), including CI/CD pipelines, Fastlane automation, build flavors, code signing, and versioning strategies.",
        ),
        Resource(
            uri="flutter://testing",
            name="Flutter Testing Guide",
            mimeType="text/markdown",
            description="Comprehensive testing strategies covering unit tests, widget tests, integration tests, golden tests, test-driven development (TDD), code coverage, and CI/CD integration.",
        ),
    ]


@app.read_resource()
async def read_resource(uri: str) -> str:
    """Read and return the content of a Flutter expertise resource."""
    resource_map = {
        "flutter://best-practices": "best_practices.md",
        "flutter://architecture": "architecture.md",
        "flutter://design-system": "design_system.md",
        "flutter://deployment": "deployment.md",
        "flutter://testing": "testing.md",
    }
    
    if uri not in resource_map:
        raise ValueError(f"Unknown resource: {uri}")
    
    content = load_resource_content(resource_map[uri])
    return content


@app.list_prompts()
async def list_prompts() -> list[Prompt]:
    """List available Flutter development prompts."""
    return [
        Prompt(
            name="code-review",
            description="Perform a senior-level code review of Flutter code, focusing on best practices, performance, and maintainability.",
            arguments=[
                {"name": "code", "description": "Flutter code to review", "required": True},
                {"name": "focus", "description": "Specific area to focus on (optional): architecture, performance, testing, security, design-system", "required": False},
            ],
        ),
        Prompt(
            name="architecture-advice",
            description="Get architecture recommendations for a Flutter project based on requirements and scale.",
            arguments=[
                {"name": "project_description", "description": "Description of the project", "required": True},
                {"name": "team_size", "description": "Team size (small/medium/large)", "required": False},
                {"name": "complexity", "description": "Project complexity (simple/medium/complex)", "required": False},
            ],
        ),
        Prompt(
            name="design-system-setup",
            description="Get recommendations for setting up a design system for a Flutter project.",
            arguments=[
                {"name": "project_size", "description": "Project size (small/medium/large)", "required": True},
                {"name": "has_designer", "description": "Do you have a designer? (yes/no)", "required": False},
                {"name": "requirements", "description": "Specific design system requirements", "required": False},
            ],
        ),
        Prompt(
            name="refactoring-suggestions",
            description="Get suggestions for refactoring Flutter code to improve quality and maintainability.",
            arguments=[
                {"name": "code", "description": "Code to refactor", "required": True},
                {"name": "goal", "description": "Refactoring goal (optional): readability, performance, testability, reusability", "required": False},
            ],
        ),
        Prompt(
            name="deployment-checklist",
            description="Get a deployment checklist for publishing Flutter apps to app stores.",
            arguments=[
                {"name": "platform", "description": "Target platform: android, ios, or both", "required": True},
                {"name": "is_first_release", "description": "Is this the first release? (yes/no)", "required": False},
            ],
        ),
        Prompt(
            name="performance-optimization",
            description="Get performance optimization recommendations for Flutter apps.",
            arguments=[
                {"name": "issue_description", "description": "Description of performance issue", "required": True},
                {"name": "widget_tree", "description": "Widget tree or relevant code (optional)", "required": False},
            ],
        ),
    ]


@app.get_prompt()
async def get_prompt(name: str, arguments: dict[str, str] | None) -> GetPromptResult:
    """Generate prompts for Flutter development assistance."""
    if arguments is None:
        arguments = {}
    
    if name == "code-review":
        code = arguments.get("code", "")
        focus = arguments.get("focus", "general")
        
        prompt_text = f"""As a senior Flutter developer, please review the following code:

```dart
{code}
```

Focus area: {focus}

Please provide:
1. **Strengths**: What's done well
2. **Issues**: Problems or anti-patterns
3. **Suggestions**: Specific improvements with code examples
4. **Best Practices**: Relevant best practices to apply

Consider:
- Code quality and readability
- Performance implications
- Testability
- Security concerns
- Flutter/Dart best practices
"""
        
        return GetPromptResult(
            description=f"Code review with focus on {focus}",
            messages=[
                PromptMessage(
                    role="user",
                    content=TextContent(type="text", text=prompt_text),
                )
            ],
        )
    
    elif name == "architecture-advice":
        description = arguments.get("project_description", "")
        team_size = arguments.get("team_size", "medium")
        complexity = arguments.get("complexity", "medium")
        
        prompt_text = f"""As a senior Flutter architect, please provide architecture recommendations for:

**Project Description**: {description}
**Team Size**: {team_size}
**Complexity**: {complexity}

Please provide:
1. **Recommended Architecture**: Which pattern to use (Clean Architecture, MVVM, etc.) and why
2. **State Management**: Best state management solution for this project
3. **Project Structure**: Recommended folder structure
4. **Key Considerations**: Important architectural decisions
5. **Scalability**: How to ensure the architecture scales with the project

Reference best practices from the Flutter architecture guide.
"""
        
        return GetPromptResult(
            description="Architecture recommendations for Flutter project",
            messages=[
                PromptMessage(
                    role="user",
                    content=TextContent(type="text", text=prompt_text),
                )
            ],
        )
    
    elif name == "refactoring-suggestions":
        code = arguments.get("code", "")
        goal = arguments.get("goal", "overall quality")
        
        prompt_text = f"""As a senior Flutter developer, please suggest refactoring improvements for:

```dart
{code}
```

Refactoring goal: {goal}

Please provide:
1. **Current Issues**: Problems with the current implementation
2. **Refactoring Steps**: Specific steps to improve the code
3. **Refactored Code**: Show the improved version
4. **Benefits**: What improvements this brings
5. **Trade-offs**: Any trade-offs to consider

Focus on practical, actionable improvements.
"""
        
        return GetPromptResult(
            description=f"Refactoring suggestions focused on {goal}",
            messages=[
                PromptMessage(
                    role="user",
                    content=TextContent(type="text", text=prompt_text),
                )
            ],
        )
    
    elif name == "deployment-checklist":
        platform = arguments.get("platform", "both")
        is_first = arguments.get("is_first_release", "no")
        
        prompt_text = f"""As a senior Flutter developer, provide a deployment checklist for:

**Platform**: {platform}
**First Release**: {is_first}

Please provide a comprehensive checklist covering:
1. **Pre-deployment**: Code quality, testing, version numbers
2. **Build Configuration**: Signing, flavors, optimization
3. **Store Requirements**: Screenshots, descriptions, metadata
4. **Technical Setup**: Certificates, provisioning, API keys
5. **Post-deployment**: Monitoring, crash reporting, analytics
6. **Platform-specific items** for {platform}

Reference the deployment guide for detailed steps.
"""
        
        return GetPromptResult(
            description=f"Deployment checklist for {platform}",
            messages=[
                PromptMessage(
                    role="user",
                    content=TextContent(type="text", text=prompt_text),
                )
            ],
        )
    
    elif name == "performance-optimization":
        issue = arguments.get("issue_description", "")
        widget_tree = arguments.get("widget_tree", "Not provided")
        
        prompt_text = f"""As a senior Flutter performance expert, help optimize:

**Performance Issue**: {issue}

**Widget Tree/Code**:
```dart
{widget_tree}
```

Please provide:
1. **Root Cause**: Likely cause of the performance issue
2. **Diagnostic Steps**: How to confirm the issue
3. **Solutions**: Specific optimization techniques with code examples
4. **Prevention**: How to prevent similar issues
5. **Tools**: Flutter DevTools features to monitor this

Consider common performance issues like:
- Unnecessary rebuilds
- Large widget trees
- Inefficient list rendering
- Image loading
- Animations
"""
        
        return GetPromptResult(
            description="Performance optimization recommendations",
            messages=[
                PromptMessage(
                    role="user",
                    content=TextContent(type="text", text=prompt_text),
                )
            ],
        )
    
    elif name == "design-system-setup":
        project_size = arguments.get("project_size", "medium")
        has_designer = arguments.get("has_designer", "no")
        requirements = arguments.get("requirements", "")
        
        prompt_text = f"""As a senior Flutter developer and UI architect, provide recommendations for setting up a design system:

**Project Size**: {project_size}
**Has Designer**: {has_designer}
**Requirements**: {requirements or "None specified"}

Please provide:
1. **Scope**: What to include in the design system for this project size
2. **Design Tokens**: Colors, typography, spacing system recommendations
3. **Component Strategy**: Which components to build first (priority order)
4. **Workflow**: How to collaborate with designer (if applicable) or create tokens
5. **Documentation**: How to document the design system
6. **Implementation Plan**: Step-by-step setup guide

Consider:
- Project size and complexity
- Team composition (with/without designer)
- Scalability and maintenance
- Developer experience

Reference the Design System guide (flutter://design-system) for detailed patterns and examples.
"""
        
        return GetPromptResult(
            description="Design system setup recommendations",
            messages=[
                PromptMessage(
                    role="user",
                    content=TextContent(type="text", text=prompt_text),
                )
            ],
        )
    
    raise ValueError(f"Unknown prompt: {name}")


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available Flutter development tools."""
    return [
        Tool(
            name="analyze_flutter_code",
            description="Analyze Flutter code for common issues, anti-patterns, and improvement opportunities based on senior developer expertise.",
            inputSchema={
                "type": "object",
                "properties": {
                    "code": {
                        "type": "string",
                        "description": "Flutter/Dart code to analyze",
                    },
                    "analysis_type": {
                        "type": "string",
                        "enum": ["full", "quick", "security", "performance"],
                        "description": "Type of analysis to perform",
                        "default": "full",
                    },
                },
                "required": ["code"],
            },
        ),
        Tool(
            name="suggest_state_management",
            description="Suggest the best state management solution based on project requirements.",
            inputSchema={
                "type": "object",
                "properties": {
                    "app_complexity": {
                        "type": "string",
                        "enum": ["simple", "medium", "complex"],
                        "description": "Complexity of the application",
                    },
                    "team_experience": {
                        "type": "string",
                        "enum": ["junior", "mid", "senior"],
                        "description": "Team's Flutter experience level",
                    },
                    "requirements": {
                        "type": "string",
                        "description": "Specific state management requirements or constraints",
                    },
                },
                "required": ["app_complexity", "team_experience"],
            },
        ),
        Tool(
            name="generate_test_template",
            description="Generate test templates (unit, widget, or integration) for Flutter code.",
            inputSchema={
                "type": "object",
                "properties": {
                    "test_type": {
                        "type": "string",
                        "enum": ["unit", "widget", "integration", "golden"],
                        "description": "Type of test to generate",
                    },
                    "code_to_test": {
                        "type": "string",
                        "description": "Code that needs tests",
                    },
                    "class_name": {
                        "type": "string",
                        "description": "Name of the class/widget to test",
                    },
                },
                "required": ["test_type", "code_to_test", "class_name"],
            },
        ),
        Tool(
            name="create_ci_cd_config",
            description="Generate CI/CD configuration for Flutter projects (GitHub Actions, GitLab CI, etc.).",
            inputSchema={
                "type": "object",
                "properties": {
                    "platform": {
                        "type": "string",
                        "enum": ["github", "gitlab", "bitbucket", "azure"],
                        "description": "CI/CD platform",
                    },
                    "target_platforms": {
                        "type": "array",
                        "items": {"type": "string", "enum": ["android", "ios", "web"]},
                        "description": "Target deployment platforms",
                    },
                    "include_tests": {
                        "type": "boolean",
                        "description": "Include test execution in pipeline",
                        "default": True,
                    },
                },
                "required": ["platform", "target_platforms"],
            },
        ),
        Tool(
            name="generate_design_component",
            description="Generate reusable Flutter UI components following design system best practices (buttons, cards, inputs, etc.).",
            inputSchema={
                "type": "object",
                "properties": {
                    "component_type": {
                        "type": "string",
                        "enum": ["button", "card", "input", "loading", "empty-state", "custom"],
                        "description": "Type of component to generate",
                    },
                    "component_name": {
                        "type": "string",
                        "description": "Name of the component (e.g., PrimaryButton, UserCard)",
                    },
                    "customization": {
                        "type": "string",
                        "description": "Specific customization requirements or variants",
                    },
                },
                "required": ["component_type", "component_name"],
            },
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Execute Flutter development tools."""
    
    if name == "analyze_flutter_code":
        code = arguments.get("code", "")
        analysis_type = arguments.get("analysis_type", "full")
        
        analysis_result = f"""# Flutter Code Analysis ({analysis_type})

## Code Analyzed:
```dart
{code[:500]}{'...' if len(code) > 500 else ''}
```

## Analysis Results:

### ✅ Strengths:
- Identify good practices found in the code

### ⚠️ Issues Found:
1. **Potential anti-patterns**: Check for common Flutter anti-patterns
2. **Performance concerns**: Look for unnecessary rebuilds, missing const
3. **Code organization**: Separation of concerns, widget composition
4. **Error handling**: Proper exception handling and null safety

### 💡 Recommendations:
1. **Use const constructors** where possible for better performance
2. **Extract widgets** to improve reusability and readability
3. **Implement proper state management** instead of setState for complex state
4. **Add error handling** for async operations
5. **Follow naming conventions** (PascalCase for classes, camelCase for variables)

### 📚 Resources:
- Review Flutter Best Practices guide (flutter://best-practices)
- Check Architecture Patterns (flutter://architecture)

**Suggestion**: For a detailed review, use the 'code-review' prompt with your code.
"""
        
        return [TextContent(type="text", text=analysis_result)]
    
    elif name == "suggest_state_management":
        complexity = arguments.get("app_complexity", "medium")
        experience = arguments.get("team_experience", "mid")
        requirements = arguments.get("requirements", "")
        
        suggestions = {
            ("simple", "junior"): "Provider - Easy to learn and sufficient for simple apps",
            ("simple", "mid"): "Provider or Riverpod - Both are good choices",
            ("simple", "senior"): "Riverpod - Modern and type-safe",
            ("medium", "junior"): "Provider - Good balance of simplicity and power",
            ("medium", "mid"): "Riverpod - Better developer experience and type safety",
            ("medium", "senior"): "Riverpod or BLoC - Depends on preference for reactive patterns",
            ("complex", "junior"): "Provider with proper architecture - Start simple",
            ("complex", "mid"): "BLoC - Structured approach for complex state",
            ("complex", "senior"): "BLoC or Clean Architecture with Riverpod - Enterprise-grade solution",
        }
        
        key = (complexity, experience)
        recommendation = suggestions.get(key, "Riverpod - Good all-around choice")
        
        result = f"""# State Management Recommendation

## Project Profile:
- **Complexity**: {complexity}
- **Team Experience**: {experience}
- **Requirements**: {requirements or "None specified"}

## Recommended Solution:
**{recommendation}**

## Why This Choice:
- Matches team experience level
- Appropriate for app complexity
- Balances ease of use with scalability

## Implementation Tips:
1. Start with a clear state management strategy
2. Keep business logic separate from UI
3. Use dependency injection
4. Write tests for your state logic

## Alternative Options:
- **GetX**: If you need routing + state management + DI in one package
- **MobX**: If you prefer reactive programming
- **Redux**: If coming from React/Redux background

**Next Steps**: Review the Architecture guide (flutter://architecture) for detailed implementation patterns.
"""
        
        return [TextContent(type="text", text=result)]
    
    elif name == "generate_test_template":
        test_type = arguments.get("test_type", "unit")
        code = arguments.get("code_to_test", "")
        class_name = arguments.get("class_name", "MyClass")
        
        templates = {
            "unit": f"""// test/{class_name.lower()}_test.dart
import 'package:flutter_test/flutter_test.dart';
import 'package:mockito/mockito.dart';
import 'package:mockito/annotations.dart';

@GenerateMocks([/* Add dependencies here */])
import '{class_name.lower()}_test.mocks.dart';

void main() {{
  group('{class_name}', () {{
    late {class_name} sut; // System Under Test
    
    setUp(() {{
      // Initialize test objects
      sut = {class_name}();
    }});
    
    tearDown(() {{
      // Clean up
    }});
    
    test('should do something when condition is met', () {{
      // Arrange
      final expected = /* expected value */;
      
      // Act
      final result = sut.someMethod();
      
      // Assert
      expect(result, expected);
    }});
    
    // Add more tests here
  }});
}}
""",
            "widget": f"""// test/widgets/{class_name.lower()}_test.dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {{
  testWidgets('{class_name} displays correctly', (WidgetTester tester) async {{
    // Build the widget
    await tester.pumpWidget(
      MaterialApp(
        home: Scaffold(
          body: {class_name}(),
        ),
      ),
    );
    
    // Verify widget renders
    expect(find.byType({class_name}), findsOneWidget);
    
    // Add more assertions
  }});
  
  testWidgets('{class_name} responds to user interaction', (WidgetTester tester) async {{
    await tester.pumpWidget(MaterialApp(home: {class_name}()));
    
    // Interact with widget
    await tester.tap(find.byType(ElevatedButton));
    await tester.pump();
    
    // Verify results
  }});
}}
""",
            "integration": f"""// integration_test/{class_name.lower()}_test.dart
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:your_app/main.dart' as app;

void main() {{
  IntegrationTestWidgetsFlutterBinding.ensureInitialized();
  
  group('end-to-end test', () {{
    testWidgets('complete user flow', (tester) async {{
      app.main();
      await tester.pumpAndSettle();
      
      // Simulate user actions
      await tester.tap(find.byKey(Key('button_key')));
      await tester.pumpAndSettle();
      
      // Verify results
      expect(find.text('Expected Text'), findsOneWidget);
    }});
  }});
}}
""",
            "golden": f"""// test/golden/{class_name.lower()}_test.dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:golden_toolkit/golden_toolkit.dart';

void main() {{
  testGoldens('{class_name} golden test', (tester) async {{
    final builder = DeviceBuilder()
      ..addScenario(
        widget: {class_name}(),
        name: 'default state',
      )
      ..addScenario(
        widget: {class_name}(/* different state */),
        name: 'alternative state',
      );
    
    await tester.pumpDeviceBuilder(builder);
    await screenMatchesGolden(tester, '{class_name.lower()}');
  }});
}}
"""
        }
        
        template = templates.get(test_type, templates["unit"])
        
        result = f"""# {test_type.title()} Test Template for {class_name}

{template}

## Next Steps:
1. Copy the template to your test directory
2. Update imports to match your project structure
3. Add specific test cases for your logic
4. Run tests: `flutter test`

## Tips:
- Follow AAA pattern (Arrange-Act-Assert)
- Test one thing per test
- Use descriptive test names
- Mock external dependencies

**Learn more**: Review the Testing guide (flutter://testing) for comprehensive testing strategies.
"""
        
        return [TextContent(type="text", text=result)]
    
    elif name == "create_ci_cd_config":
        platform = arguments.get("platform", "github")
        targets = arguments.get("target_platforms", ["android"])
        include_tests = arguments.get("include_tests", True)
        
        configs = {
            "github": """name: Flutter CI/CD

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: subosito/flutter-action@v2
        with:
          flutter-version: '3.19.0'
      
      - name: Install dependencies
        run: flutter pub get
      
      - name: Analyze code
        run: flutter analyze
      
      - name: Run tests
        run: flutter test --coverage
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3

  build:
    needs: test
    runs-on: ubuntu-latest
    strategy:
      matrix:
        platform: """ + str(targets) + """
    steps:
      - uses: actions/checkout@v3
      - uses: subosito/flutter-action@v2
      
      - name: Build ${{ matrix.platform }}
        run: |
          if [ "${{ matrix.platform }}" == "android" ]; then
            flutter build apk --release
          elif [ "${{ matrix.platform }}" == "ios" ]; then
            flutter build ios --release --no-codesign
          elif [ "${{ matrix.platform }}" == "web" ]; then
            flutter build web --release
          fi
""",
            "gitlab": """.gitlab-ci.yml content here""",
        }
        
        config = configs.get(platform, configs["github"])
        
        result = f"""# CI/CD Configuration for {platform.title()}

## Configuration File:
```.yaml
{config}
```

## Setup Instructions:
1. Create `.github/workflows/ci.yml` (for GitHub Actions)
2. Add repository secrets for deployment:
   - KEYSTORE_BASE64 (Android signing)
   - STORE_PASSWORD
   - KEY_PASSWORD
   - Certificates for iOS
3. Commit and push to trigger the pipeline

## Features Included:
- ✅ Dependency installation
- ✅ Code analysis
{"- ✅ Test execution with coverage" if include_tests else ""}
- ✅ Build for: {', '.join(targets)}

**Learn more**: Review the Deployment guide (flutter://deployment) for detailed CI/CD setup.
"""
        
        return [TextContent(type="text", text=result)]
    
    elif name == "generate_design_component":
        component_type = arguments.get("component_type", "button")
        component_name = arguments.get("component_name", "AppComponent")
        customization = arguments.get("customization", "")
        
        component_templates = {
            "button": f'''// lib/shared/widgets/buttons/{component_name.lower()}.dart
import 'package:flutter/material.dart';

class {component_name} extends StatelessWidget {{
  final String label;
  final VoidCallback? onPressed;
  final bool isLoading;
  final IconData? icon;
  
  const {component_name}({{
    Key? key,
    required this.label,
    this.onPressed,
    this.isLoading = false,
    this.icon,
  }}) : super(key: key);
  
  @override
  Widget build(BuildContext context) {{
    return SizedBox(
      height: 48,
      child: ElevatedButton(
        onPressed: isLoading ? null : onPressed,
        child: isLoading
            ? const SizedBox(
                height: 20,
                width: 20,
                child: CircularProgressIndicator(strokeWidth: 2),
              )
            : Row(
                mainAxisSize: MainAxisSize.min,
                children: [
                  if (icon != null) ...[
                    Icon(icon, size: 20),
                    const SizedBox(width: 8),
                  ],
                  Text(label),
                ],
              ),
      ),
    );
  }}
}}''',
            "card": f'''// lib/shared/widgets/cards/{component_name.lower()}.dart
import 'package:flutter/material.dart';

class {component_name} extends StatelessWidget {{
  final Widget child;
  final EdgeInsets? padding;
  final VoidCallback? onTap;
  final Color? backgroundColor;
  
  const {component_name}({{
    Key? key,
    required this.child,
    this.padding,
    this.onTap,
    this.backgroundColor,
  }}) : super(key: key);
  
  @override
  Widget build(BuildContext context) {{
    final card = Container(
      padding: padding ?? const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: backgroundColor ?? Theme.of(context).cardColor,
        borderRadius: BorderRadius.circular(12),
        boxShadow: [
          BoxShadow(
            color: Colors.black.withOpacity(0.05),
            blurRadius: 4,
            offset: const Offset(0, 1),
          ),
        ],
      ),
      child: child,
    );
    
    if (onTap != null) {{
      return InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(12),
        child: card,
      );
    }}
    
    return card;
  }}
}}''',
            "input": f'''// lib/shared/widgets/inputs/{component_name.lower()}.dart
import 'package:flutter/material.dart';

class {component_name} extends StatelessWidget {{
  final String? label;
  final String? hint;
  final String? errorText;
  final TextEditingController? controller;
  final bool obscureText;
  final TextInputType? keyboardType;
  final ValueChanged<String>? onChanged;
  final IconData? prefixIcon;
  final Widget? suffixIcon;
  
  const {component_name}({{
    Key? key,
    this.label,
    this.hint,
    this.errorText,
    this.controller,
    this.obscureText = false,
    this.keyboardType,
    this.onChanged,
    this.prefixIcon,
    this.suffixIcon,
  }}) : super(key: key);
  
  @override
  Widget build(BuildContext context) {{
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        if (label != null) ...[
          Text(
            label!,
            style: const TextStyle(
              fontSize: 14,
              fontWeight: FontWeight.w500,
            ),
          ),
          const SizedBox(height: 8),
        ],
        TextField(
          controller: controller,
          obscureText: obscureText,
          keyboardType: keyboardType,
          onChanged: onChanged,
          decoration: InputDecoration(
            hintText: hint,
            errorText: errorText,
            prefixIcon: prefixIcon != null ? Icon(prefixIcon) : null,
            suffixIcon: suffixIcon,
            filled: true,
            border: OutlineInputBorder(
              borderRadius: BorderRadius.circular(8),
              borderSide: BorderSide.none,
            ),
          ),
        ),
      ],
    );
  }}
}}''',
            "loading": f'''// lib/shared/widgets/loading/{component_name.lower()}.dart
import 'package:flutter/material.dart';

class {component_name} extends StatelessWidget {{
  final String? message;
  final double size;
  
  const {component_name}({{
    Key? key,
    this.message,
    this.size = 40,
  }}) : super(key: key);
  
  @override
  Widget build(BuildContext context) {{
    return Center(
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          SizedBox(
            height: size,
            width: size,
            child: const CircularProgressIndicator(),
          ),
          if (message != null) ...[
            const SizedBox(height: 16),
            Text(
              message!,
              style: const TextStyle(fontSize: 14),
            ),
          ],
        ],
      ),
    );
  }}
}}''',
            "empty-state": f'''// lib/shared/widgets/empty/{component_name.lower()}.dart
import 'package:flutter/material.dart';

class {component_name} extends StatelessWidget {{
  final IconData icon;
  final String title;
  final String? description;
  final String? actionLabel;
  final VoidCallback? onAction;
  
  const {component_name}({{
    Key? key,
    required this.icon,
    required this.title,
    this.description,
    this.actionLabel,
    this.onAction,
  }}) : super(key: key);
  
  @override
  Widget build(BuildContext context) {{
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(32),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(
              icon,
              size: 64,
              color: Colors.grey,
            ),
            const SizedBox(height: 16),
            Text(
              title,
              style: const TextStyle(
                fontSize: 20,
                fontWeight: FontWeight.w600,
              ),
              textAlign: TextAlign.center,
            ),
            if (description != null) ...[
              const SizedBox(height: 8),
              Text(
                description!,
                style: const TextStyle(
                  fontSize: 14,
                  color: Colors.grey,
                ),
                textAlign: TextAlign.center,
              ),
            ],
            if (actionLabel != null && onAction != null) ...[
              const SizedBox(height: 24),
              ElevatedButton(
                onPressed: onAction,
                child: Text(actionLabel!),
              ),
            ],
          ],
        ),
      ),
    );
  }}
}}''',
            "custom": f'''// lib/shared/widgets/{component_name.lower()}.dart
import 'package:flutter/material.dart';

/// Custom component: {component_name}
/// Customization: {customization or "None specified"}
class {component_name} extends StatelessWidget {{
  const {component_name}({{Key? key}}) : super(key: key);
  
  @override
  Widget build(BuildContext context) {{
    return Container(
      child: const Center(
        child: Text('Custom Component - Add your implementation'),
      ),
    );
  }}
}}''',
        }
        
        template = component_templates.get(component_type, component_templates["custom"])
        
        result = f"""# {component_name} Component

## Generated Code:

```dart
{template}
```

## Usage Example:

```dart
{component_name}(
  // Add your properties here
)
```

## Customization Notes:
{customization or "No specific customization requirements"}

## Next Steps:
1. Save the component to your project
2. Import design tokens (AppColors, AppSpacing, AppTypography)
3. Customize styling to match your design system
4. Add variants if needed
5. Write widget tests

## Design System Integration:
- Use design tokens for colors, spacing, and typography
- Follow naming conventions
- Make components const where possible
- Document the component's purpose and usage

**Learn more**: Review the Design System guide (flutter://design-system) for best practices.
"""
        
        return [TextContent(type="text", text=result)]
    
    raise ValueError(f"Unknown tool: {name}")


async def main():
    """Run the MCP server."""
    logger.info("Starting MCP Flutter Senior Server...")
    
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options(),
        )


if __name__ == "__main__":
    asyncio.run(main())
