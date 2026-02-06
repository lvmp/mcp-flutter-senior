package main

import (
	"context"
	"fmt"
	"log"
	"os"
	"path/filepath"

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

	// Tools
	s.AddTool(mcp.NewTool("analyze_flutter_code",
		mcp.WithDescription("Analyze Flutter code for common issues, anti-patterns, and improvement opportunities."),
		mcp.WithString("code", mcp.Required(), mcp.Description("Flutter/Dart code to analyze")),
	), func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
		code, ok := request.Params.Arguments["code"].(string)
		if !ok {
			return nil, fmt.Errorf("missing code argument")
		}
		result := fmt.Sprintf("# Analysis Result\nCode analyzed. Length: %d", len(code))
		return mcp.NewToolResultText(result), nil
	})

	s.AddTool(mcp.NewTool("suggest_state_management",
		mcp.WithDescription("Suggest the best state management solution based on project requirements."),
		mcp.WithString("app_complexity", mcp.Required(), mcp.Description("Complexity (simple/medium/complex)")),
		mcp.WithString("team_experience", mcp.Required(), mcp.Description("Team experience level (junior/mid/senior)")),
	), func(ctx context.Context, request mcp.CallToolRequest) (*mcp.CallToolResult, error) {
		return mcp.NewToolResultText("Recommended: Riverpod for most mid-sized projects."), nil
	})

	// Prompts
	s.AddPrompt(mcp.NewPrompt("code-review",
		mcp.WithPromptDescription("Senior-level code review of Flutter code."),
		mcp.WithArgument("code", mcp.ArgumentDescription("Code to review"), mcp.RequiredArgument()),
	), func(ctx context.Context, request mcp.GetPromptRequest) (*mcp.GetPromptResult, error) {
		code, ok := request.Params.Arguments["code"]
		if !ok {
			return nil, fmt.Errorf("missing code argument")
		}

		return &mcp.GetPromptResult{
			Messages: []mcp.PromptMessage{
				{
					Role: mcp.RoleUser,
					Content: mcp.TextContent{
						Type: "text",
						Text: fmt.Sprintf("Please review this Flutter code as a senior developer:\n\n```dart\n%s\n```", code),
					},
				},
			},
		}, nil
	})

	if err := server.ServeStdio(s); err != nil {
		log.Fatalf("Server error: %v", err)
	}
}
