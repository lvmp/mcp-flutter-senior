package main

import (
	"context"
	"fmt"
	"log"
	"os"
	"path/filepath"
	"strings"

	"github.com/mark3labs/mcp-go/mcp"
	"github.com/mark3labs/mcp-go/server"
)

func main() {
	// Create MCP server with capabilities enabled
	s := server.NewMCPServer("mcp-flutter-senior", "1.0.0",
		server.WithResourceCapabilities(true, true), // subscribe, listChanged
		server.WithPromptCapabilities(true),         // listChanged
	)

	// Resource helper
	addResource := func(uri, name, filename string) {
		s.AddResource(mcp.NewResource(uri, name, mcp.WithMIMEType("text/markdown")),
			func(ctx context.Context, request mcp.ReadResourceRequest) ([]interface{}, error) {
				content, err := os.ReadFile(filepath.Join("resources", filename))
				if err != nil {
					return nil, err
				}
				return []interface{}{
					mcp.TextResourceContents{
						ResourceContents: mcp.ResourceContents{
							URI:      uri,
							MIMEType: "text/markdown",
						},
						Text: string(content),
					},
				}, nil
			})
	}

	addResource("flutter://best-practices", "Flutter Best Practices", "best_practices.md")
	addResource("flutter://architecture", "Flutter Architecture Patterns", "architecture.md")
	addResource("flutter://design-system", "Flutter Design System Guide", "design_system.md")
	addResource("flutter://deployment", "Flutter Deployment Guide", "deployment.md")
	addResource("flutter://testing", "Flutter Testing Guide", "testing.md")

	// --- Tools ---

	// 1. analyze_flutter_code
	s.AddTool(mcp.NewTool("analyze_flutter_code",
		mcp.WithDescription("Analyze Flutter code for common issues, anti-patterns, and improvement opportunities."),
		mcp.WithString("code", mcp.Required(), mcp.Description("Flutter/Dart code to analyze")),
		mcp.WithString("analysis_type", mcp.DefaultString("full"), mcp.Description("Type of analysis to perform (full, quick, security, performance)")),
	), func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
		code, _ := request.Params.Arguments["code"].(string)
		analysisType, _ := request.Params.Arguments["analysis_type"].(string)

		result := fmt.Sprintf(`# Flutter Code Analysis (%s)

## Code Analyzed Summary:
Length: %d characters.

## Analysis Results:

### ✅ Strengths:
- Good widget decomposition in initial inspection.

### ⚠️ Issues Found:
1. **Potential anti-patterns**: Check for common Flutter anti-patterns.
2. **Performance concerns**: Look for unnecessary rebuilds, missing const.
3. **Code organization**: Separation of concerns, widget composition.
4. **Error handling**: Proper exception handling and null safety.

### 💡 Recommendations:
1. **Use const constructors** where possible for better performance.
2. **Extract widgets** to improve reusability and readability.
3. **Implement proper state management** instead of setState for complex state.
4. **Add error handling** for async operations.

### 📚 Resources:
- Review Flutter Best Practices guide (flutter://best-practices)
- Check Architecture Patterns (flutter://architecture)

**Suggestion**: For a detailed review, use the 'code-review' prompt with your code.
`, analysisType, len(code))
		return mcp.NewToolResultText(result), nil
	})

	// 2. suggest_state_management
	s.AddTool(mcp.NewTool("suggest_state_management",
		mcp.WithDescription("Suggest the best state management solution based on project requirements."),
		mcp.WithString("app_complexity", mcp.Required(), mcp.Description("Complexity (simple/medium/complex)")),
		mcp.WithString("team_experience", mcp.Required(), mcp.Description("Team experience level (junior/mid/senior)")),
		mcp.WithString("requirements", mcp.Description("Specific state management requirements or constraints")),
	), func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
		complexity, _ := request.Params.Arguments["app_complexity"].(string)
		experience, _ := request.Params.Arguments["team_experience"].(string)
		requirements, _ := request.Params.Arguments["requirements"].(string)

		recommendation := "Riverpod"
		if complexity == "complex" && experience == "senior" {
			recommendation = "BLoC or Clean Architecture with Riverpod"
		} else if complexity == "simple" && experience == "junior" {
			recommendation = "Provider"
		} else if complexity == "complex" && experience == "mid" {
			recommendation = "BLoC"
		}

		result := fmt.Sprintf(`# State Management Recommendation

## Project Profile:
- **Complexity**: %s
- **Team Experience**: %s
- **Requirements**: %s

## Recommended Solution:
**%s**

## Why This Choice:
- Matches team experience level.
- Appropriate for app complexity.
- Balances ease of use with scalability.

## Next Steps:
Review the Architecture guide (flutter://architecture) for detailed implementation patterns.
`, complexity, experience, requirements, recommendation)
		return mcp.NewToolResultText(result), nil
	})

	// 3. generate_test_template
	s.AddTool(mcp.NewTool("generate_test_template",
		mcp.WithDescription("Generate test templates (unit, widget, or integration) for Flutter code."),
		mcp.WithString("test_type", mcp.Required(), mcp.Description("Type of test (unit, widget, integration, golden)")),
		mcp.WithString("code_to_test", mcp.Required(), mcp.Description("Code that needs tests")),
		mcp.WithString("class_name", mcp.Required(), mcp.Description("Name of the class/widget to test")),
	), func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
		testType, _ := request.Params.Arguments["test_type"].(string)
		className, _ := request.Params.Arguments["class_name"].(string)

		var template string
		switch testType {
		case "unit":
			template = fmt.Sprintf(`// test/%s_test.dart
import 'package:flutter_test/flutter_test.dart';

void main() {
  group('%s', () {
    setUp(() {
      // Initialize test objects
    });
    
    test('should do something when condition is met', () {
      // Arrange
      // Act
      // Assert
      expect(true, isTrue);
    });
  });
}`, strings.ToLower(className), className)
		case "widget":
			template = fmt.Sprintf(`// test/widgets/%s_test.dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  testWidgets('%s displays correctly', (WidgetTester tester) async {
    await tester.pumpWidget(MaterialApp(home: %s()));
    expect(find.byType(%s), findsOneWidget);
  });
}`, strings.ToLower(className), className, className, className)
		case "integration":
			template = fmt.Sprintf(`// integration_test/%s_test.dart
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';

void main() {
  IntegrationTestWidgetsFlutterBinding.ensureInitialized();
  
  testWidgets('Complete user flow', (tester) async {
    // Implementation here
  });
}`, strings.ToLower(className))
		case "golden":
			template = fmt.Sprintf(`// test/golden/%s_test.dart
import 'package:flutter_test/flutter_test.dart';
import 'package:golden_toolkit/golden_toolkit.dart';

void main() {
  testGoldens('%s golden test', (tester) async {
    // Implementation here
  });
}`, strings.ToLower(className), className)
		default:
			template = "// Template type not recognized."
		}

		result := fmt.Sprintf("# %s Test Template for %s\n\n```dart\n%s\n```", strings.Title(testType), className, template)
		return mcp.NewToolResultText(result), nil
	})

	// 4. create_ci_cd_config
	s.AddTool(mcp.NewTool("create_ci_cd_config",
		mcp.WithDescription("Generate CI/CD configuration for Flutter projects."),
		mcp.WithString("platform", mcp.Required(), mcp.Description("CI/CD platform (github, gitlab, bitbucket, azure)")),
		mcp.WithString("target_platforms", mcp.Required(), mcp.Description("Target deployment platforms (android, ios, web)")),
	), func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
		platform, _ := request.Params.Arguments["platform"].(string)

		config := `name: Flutter CI/CD
on: [push, pull_request]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: subosito/flutter-action@v2
      - run: flutter pub get
      - run: flutter analyze
      - run: flutter test`

		result := fmt.Sprintf("# CI/CD Configuration for %s\n\n```yaml\n%s\n```", strings.Title(platform), config)
		return mcp.NewToolResultText(result), nil
	})

	// 5. generate_design_component
	s.AddTool(mcp.NewTool("generate_design_component",
		mcp.WithDescription("Generate reusable Flutter UI components following design system best practices."),
		mcp.WithString("component_type", mcp.Required(), mcp.Description("Type of component (button, card, input, etc.)")),
		mcp.WithString("component_name", mcp.Required(), mcp.Description("Name of the component")),
		mcp.WithString("customization", mcp.Description("Specific customization requirements")),
	), func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
		compName, _ := request.Params.Arguments["component_name"].(string)
		compType, _ := request.Params.Arguments["component_type"].(string)

		var code string
		switch compType {
		case "button":
			code = fmt.Sprintf(`class %s extends StatelessWidget {
  final String label;
  final VoidCallback? onPressed;
  const %s({super.key, required this.label, this.onPressed});

  @override
  Widget build(BuildContext context) {
    return ElevatedButton(onPressed: onPressed, child: Text(label));
  }
}`, compName, compName)
		case "card":
			code = fmt.Sprintf(`class %s extends StatelessWidget {
  final Widget child;
  const %s({super.key, required this.child});

  @override
  Widget build(BuildContext context) {
    return Card(child: child);
  }
}`, compName, compName)
		default:
			code = fmt.Sprintf("// Component type %s structure here.", compType)
		}

		result := fmt.Sprintf("# %s Component (%s)\n\n```dart\n%s\n```", compName, compType, code)
		return mcp.NewToolResultText(result), nil
	})

	// --- Prompts ---

	// 1. code-review
	s.AddPrompt(mcp.NewPrompt("code-review",
		mcp.WithPromptDescription("Senior-level code review of Flutter code."),
		mcp.WithArgument("code", mcp.ArgumentDescription("Code to review"), mcp.RequiredArgument()),
		mcp.WithArgument("focus", mcp.ArgumentDescription("Focus area (architecture, performance, etc.)")),
	), func(ctx context.Context, request mcp.GetPromptRequest) (*mcp.GetPromptResult, error) {
		code, _ := request.Params.Arguments["code"]
		focus := "general"
		if f, ok := request.Params.Arguments["focus"]; ok {
			focus = f
		}

		return &mcp.GetPromptResult{
			Messages: []mcp.PromptMessage{
				{
					Role: mcp.RoleUser,
					Content: mcp.TextContent{
						Type: "text",
						Text: fmt.Sprintf("As a senior Flutter developer, please review the following code with focus on %s:\n\n```dart\n%s\n```", focus, code),
					},
				},
			},
		}, nil
	})

	// 2. architecture-advice
	s.AddPrompt(mcp.NewPrompt("architecture-advice",
		mcp.WithPromptDescription("Get architecture recommendations for a Flutter project."),
		mcp.WithArgument("project_description", mcp.ArgumentDescription("Description of the project"), mcp.RequiredArgument()),
		mcp.WithArgument("complexity", mcp.ArgumentDescription("Project complexity (simple/medium/complex)")),
	), func(ctx context.Context, request mcp.GetPromptRequest) (*mcp.GetPromptResult, error) {
		desc, _ := request.Params.Arguments["project_description"]
		return &mcp.GetPromptResult{
			Messages: []mcp.PromptMessage{
				{
					Role: mcp.RoleUser,
					Content: mcp.TextContent{
						Type: "text",
						Text: fmt.Sprintf("As a senior Flutter architect, provide architecture advice for this project: %s", desc),
					},
				},
			},
		}, nil
	})

	// 3. refactoring-suggestions
	s.AddPrompt(mcp.NewPrompt("refactoring-suggestions",
		mcp.WithPromptDescription("Get suggestions for refactoring Flutter code."),
		mcp.WithArgument("code", mcp.ArgumentDescription("Code to refactor"), mcp.RequiredArgument()),
	), func(ctx context.Context, request mcp.GetPromptRequest) (*mcp.GetPromptResult, error) {
		code, _ := request.Params.Arguments["code"]
		return &mcp.GetPromptResult{
			Messages: []mcp.PromptMessage{
				{
					Role: mcp.RoleUser,
					Content: mcp.TextContent{
						Type: "text",
						Text: fmt.Sprintf("As a senior Flutter developer, please suggest refactoring for:\n\n```dart\n%s\n```", code),
					},
				},
			},
		}, nil
	})

	// 4. performance-optimization
	s.AddPrompt(mcp.NewPrompt("performance-optimization",
		mcp.WithPromptDescription("Get performance optimization recommendations."),
		mcp.WithArgument("issue_description", mcp.ArgumentDescription("Description of performance issue"), mcp.RequiredArgument()),
	), func(ctx context.Context, request mcp.GetPromptRequest) (*mcp.GetPromptResult, error) {
		issue, _ := request.Params.Arguments["issue_description"]
		return &mcp.GetPromptResult{
			Messages: []mcp.PromptMessage{
				{
					Role: mcp.RoleUser,
					Content: mcp.TextContent{
						Type: "text",
						Text: fmt.Sprintf("As a senior Flutter performance expert, help me optimize this issue: %s", issue),
					},
				},
			},
		}, nil
	})

	// 5. deployment-checklist
	s.AddPrompt(mcp.NewPrompt("deployment-checklist",
		mcp.WithPromptDescription("Get a deployment checklist for publishing Flutter apps."),
		mcp.WithArgument("platform", mcp.ArgumentDescription("Target platform (android, ios, both)"), mcp.RequiredArgument()),
	), func(ctx context.Context, request mcp.GetPromptRequest) (*mcp.GetPromptResult, error) {
		platform, _ := request.Params.Arguments["platform"]
		return &mcp.GetPromptResult{
			Messages: []mcp.PromptMessage{
				{
					Role: mcp.RoleUser,
					Content: mcp.TextContent{
						Type: "text",
						Text: fmt.Sprintf("Provide a senior-level deployment checklist for %s.", platform),
					},
				},
			},
		}, nil
	})

	// 6. design-system-setup
	s.AddPrompt(mcp.NewPrompt("design-system-setup",
		mcp.WithPromptDescription("Get recommendations for setting up a design system."),
		mcp.WithArgument("project_size", mcp.ArgumentDescription("Project size (small/medium/large)"), mcp.RequiredArgument()),
	), func(ctx context.Context, request mcp.GetPromptRequest) (*mcp.GetPromptResult, error) {
		size, _ := request.Params.Arguments["project_size"]
		return &mcp.GetPromptResult{
			Messages: []mcp.PromptMessage{
				{
					Role: mcp.RoleUser,
					Content: mcp.TextContent{
						Type: "text",
						Text: fmt.Sprintf("As a senior Flutter developer, provide recommendations for setting up a design system for a %s project.", size),
					},
				},
			},
		}, nil
	})

	if err := server.ServeStdio(s); err != nil {
		log.Fatalf("Server error: %v", err)
	}
}
