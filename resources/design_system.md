# Flutter Design System - Senior Developer Guide

## 🎨 Overview

A Design System is a collection of reusable components, design tokens, patterns, and guidelines that ensure consistency across your Flutter application. It's the foundation for scalable, maintainable UI development.

---

## Why Design Systems Matter

### Benefits
- **Consistency**: Same look and feel across the entire app
- **Efficiency**: Reuse components instead of rebuilding
- **Scalability**: Easy to add new features maintaining standards
- **Maintainability**: Changes in one place affect everywhere
- **Collaboration**: Clear contract between designers and developers
- **Quality**: Tested components reduce bugs

---

## Design Tokens (Foundation)

Design tokens are the visual design atoms: colors, typography, spacing, shadows, etc.

### Color System

```dart
// lib/core/theme/app_colors.dart
class AppColors {
  // Private constructor to prevent instantiation
  AppColors._();
  
  // Brand Colors
  static const Color primary = Color(0xFF6366F1);      // Indigo
  static const Color primaryDark = Color(0xFF4F46E5);
  static const Color primaryLight = Color(0xFF818CF8);
  
  static const Color secondary = Color(0xFFEC4899);    // Pink
  static const Color secondaryDark = Color(0xFFDB2777);
  static const Color secondaryLight = Color(0xFFF472B6);
  
  // Neutral Colors
  static const Color neutral50 = Color(0xFFFAFAFA);
  static const Color neutral100 = Color(0xFFF5F5F5);
  static const Color neutral200 = Color(0xFFE5E5E5);
  static const Color neutral300 = Color(0xFFD4D4D4);
  static const Color neutral400 = Color(0xFFA3A3A3);
  static const Color neutral500 = Color(0xFF737373);
  static const Color neutral600 = Color(0xFF525252);
  static const Color neutral700 = Color(0xFF404040);
  static const Color neutral800 = Color(0xFF262626);
  static const Color neutral900 = Color(0xFF171717);
  
  // Semantic Colors
  static const Color success = Color(0xFF10B981);
  static const Color warning = Color(0xFFF59E0B);
  static const Color error = Color(0xFFEF4444);
  static const Color info = Color(0xFF3B82F6);
  
  // Surface Colors
  static const Color surface = Color(0xFFFFFFFF);
  static const Color background = Color(0xFFFAFAFA);
  static const Color card = Color(0xFFFFFFFF);
  
  // Dark Mode
  static const Color surfaceDark = Color(0xFF1F1F1F);
  static const Color backgroundDark = Color(0xFF121212);
  static const Color cardDark = Color(0xFF2C2C2C);
}
```

### Typography System

```dart
// lib/core/theme/app_typography.dart
import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';

class AppTypography {
  AppTypography._();
  
  // Font Family
  static const String fontFamily = 'Inter';
  
  // Font Weights
  static const FontWeight light = FontWeight.w300;
  static const FontWeight regular = FontWeight.w400;
  static const FontWeight medium = FontWeight.w500;
  static const FontWeight semiBold = FontWeight.w600;
  static const FontWeight bold = FontWeight.w700;
  
  // Headings
  static TextStyle h1 = GoogleFonts.inter(
    fontSize: 32,
    fontWeight: bold,
    height: 1.2,
    letterSpacing: -0.5,
  );
  
  static TextStyle h2 = GoogleFonts.inter(
    fontSize: 28,
    fontWeight: bold,
    height: 1.3,
  );
  
  static TextStyle h3 = GoogleFonts.inter(
    fontSize: 24,
    fontWeight: semiBold,
    height: 1.3,
  );
  
  static TextStyle h4 = GoogleFonts.inter(
    fontSize: 20,
    fontWeight: semiBold,
    height: 1.4,
  );
  
  // Body Text
  static TextStyle bodyLarge = GoogleFonts.inter(
    fontSize: 16,
    fontWeight: regular,
    height: 1.5,
  );
  
  static TextStyle bodyMedium = GoogleFonts.inter(
    fontSize: 14,
    fontWeight: regular,
    height: 1.5,
  );
  
  static TextStyle bodySmall = GoogleFonts.inter(
    fontSize: 12,
    fontWeight: regular,
    height: 1.5,
  );
  
  // Special
  static TextStyle caption = GoogleFonts.inter(
    fontSize: 12,
    fontWeight: regular,
    height: 1.4,
    letterSpacing: 0.4,
  );
  
  static TextStyle button = GoogleFonts.inter(
    fontSize: 14,
    fontWeight: semiBold,
    height: 1.2,
    letterSpacing: 0.5,
  );
  
  static TextStyle overline = GoogleFonts.inter(
    fontSize: 10,
    fontWeight: medium,
    height: 1.6,
    letterSpacing: 1.5,
  );
}
```

### Spacing System

```dart
// lib/core/theme/app_spacing.dart
class AppSpacing {
  AppSpacing._();
  
  // Base unit (4px)
  static const double unit = 4.0;
  
  // Spacing scale (4px increments)
  static const double xs = unit;           // 4px
  static const double sm = unit * 2;       // 8px
  static const double md = unit * 3;       // 12px
  static const double lg = unit * 4;       // 16px
  static const double xl = unit * 6;       // 24px
  static const double xxl = unit * 8;      // 32px
  static const double xxxl = unit * 12;    // 48px
  
  // Semantic spacing
  static const double cardPadding = lg;
  static const double screenPadding = lg;
  static const double sectionSpacing = xl;
  static const double componentSpacing = md;
}
```

### Border Radius System

```dart
// lib/core/theme/app_radius.dart
class AppRadius {
  AppRadius._();
  
  static const double none = 0;
  static const double sm = 4;
  static const double md = 8;
  static const double lg = 12;
  static const double xl = 16;
  static const double xxl = 24;
  static const double full = 9999; // Fully rounded
  
  // Semantic radius
  static const double button = md;
  static const double card = lg;
  static const double dialog = xl;
  static const double input = md;
}
```

### Shadow System

```dart
// lib/core/theme/app_shadows.dart
import 'package:flutter/material.dart';

class AppShadows {
  AppShadows._();
  
  static List<BoxShadow> sm = [
    BoxShadow(
      color: Colors.black.withOpacity(0.05),
      blurRadius: 4,
      offset: const Offset(0, 1),
    ),
  ];
  
  static List<BoxShadow> md = [
    BoxShadow(
      color: Colors.black.withOpacity(0.1),
      blurRadius: 8,
      offset: const Offset(0, 2),
    ),
  ];
  
  static List<BoxShadow> lg = [
    BoxShadow(
      color: Colors.black.withOpacity(0.1),
      blurRadius: 16,
      offset: const Offset(0, 4),
    ),
  ];
  
  static List<BoxShadow> xl = [
    BoxShadow(
      color: Colors.black.withOpacity(0.15),
      blurRadius: 24,
      offset: const Offset(0, 8),
    ),
  ];
}
```

---

## Theme Configuration

### Complete Theme Setup

```dart
// lib/core/theme/app_theme.dart
import 'package:flutter/material.dart';

class AppTheme {
  AppTheme._();
  
  static ThemeData light = ThemeData(
    useMaterial3: true,
    colorScheme: ColorScheme.light(
      primary: AppColors.primary,
      secondary: AppColors.secondary,
      error: AppColors.error,
      surface: AppColors.surface,
      background: AppColors.background,
    ),
    
    // Typography
    textTheme: TextTheme(
      displayLarge: AppTypography.h1,
      displayMedium: AppTypography.h2,
      displaySmall: AppTypography.h3,
      headlineMedium: AppTypography.h4,
      bodyLarge: AppTypography.bodyLarge,
      bodyMedium: AppTypography.bodyMedium,
      bodySmall: AppTypography.bodySmall,
      labelLarge: AppTypography.button,
    ),
    
    // Components
    elevatedButtonTheme: ElevatedButtonThemeData(
      style: ElevatedButton.styleFrom(
        padding: const EdgeInsets.symmetric(
          horizontal: AppSpacing.lg,
          vertical: AppSpacing.md,
        ),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(AppRadius.button),
        ),
        elevation: 0,
      ),
    ),
    
    cardTheme: CardTheme(
      elevation: 0,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(AppRadius.card),
      ),
      margin: const EdgeInsets.all(AppSpacing.md),
    ),
    
    inputDecorationTheme: InputDecorationTheme(
      filled: true,
      fillColor: AppColors.neutral100,
      border: OutlineInputBorder(
        borderRadius: BorderRadius.circular(AppRadius.input),
        borderSide: BorderSide.none,
      ),
      contentPadding: const EdgeInsets.all(AppSpacing.lg),
    ),
  );
  
  static ThemeData dark = ThemeData(
    useMaterial3: true,
    brightness: Brightness.dark,
    colorScheme: ColorScheme.dark(
      primary: AppColors.primaryLight,
      secondary: AppColors.secondaryLight,
      error: AppColors.error,
      surface: AppColors.surfaceDark,
      background: AppColors.backgroundDark,
    ),
    // ... similar configuration for dark mode
  );
}
```

---

## Reusable Components

### Button Components

```dart
// lib/shared/widgets/buttons/primary_button.dart
class PrimaryButton extends StatelessWidget {
  final String label;
  final VoidCallback? onPressed;
  final bool isLoading;
  final IconData? icon;
  final ButtonSize size;
  
  const PrimaryButton({
    Key? key,
    required this.label,
    this.onPressed,
    this.isLoading = false,
    this.icon,
    this.size = ButtonSize.medium,
  }) : super(key: key);
  
  @override
  Widget build(BuildContext context) {
    return SizedBox(
      height: _getHeight(),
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
                    const SizedBox(width: AppSpacing.sm),
                  ],
                  Text(label),
                ],
              ),
      ),
    );
  }
  
  double _getHeight() {
    switch (size) {
      case ButtonSize.small:
        return 32;
      case ButtonSize.medium:
        return 44;
      case ButtonSize.large:
        return 56;
    }
  }
}

enum ButtonSize { small, medium, large }
```

### Card Components

```dart
// lib/shared/widgets/cards/app_card.dart
class AppCard extends StatelessWidget {
  final Widget child;
  final EdgeInsets? padding;
  final VoidCallback? onTap;
  final Color? backgroundColor;
  
  const AppCard({
    Key? key,
    required this.child,
    this.padding,
    this.onTap,
    this.backgroundColor,
  }) : super(key: key);
  
  @override
  Widget build(BuildContext context) {
    final card = Container(
      padding: padding ?? const EdgeInsets.all(AppSpacing.lg),
      decoration: BoxDecoration(
        color: backgroundColor ?? Theme.of(context).cardColor,
        borderRadius: BorderRadius.circular(AppRadius.card),
        boxShadow: AppShadows.sm,
      ),
      child: child,
    );
    
    if (onTap != null) {
      return InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(AppRadius.card),
        child: card,
      );
    }
    
    return card;
  }
}
```

### Input Components

```dart
// lib/shared/widgets/inputs/app_text_field.dart
class AppTextField extends StatelessWidget {
  final String? label;
  final String? hint;
  final String? errorText;
  final TextEditingController? controller;
  final bool obscureText;
  final TextInputType? keyboardType;
  final ValueChanged<String>? onChanged;
  final IconData? prefixIcon;
  final Widget? suffixIcon;
  
  const AppTextField({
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
  }) : super(key: key);
  
  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        if (label != null) ...[
          Text(
            label!,
            style: AppTypography.bodyMedium.copyWith(
              fontWeight: AppTypography.medium,
            ),
          ),
          const SizedBox(height: AppSpacing.sm),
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
          ),
        ),
      ],
    );
  }
}
```

### Loading Components

```dart
// lib/shared/widgets/loading/app_loading.dart
class AppLoading extends StatelessWidget {
  final String? message;
  final double size;
  
  const AppLoading({
    Key? key,
    this.message,
    this.size = 40,
  }) : super(key: key);
  
  @override
  Widget build(BuildContext context) {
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
            const SizedBox(height: AppSpacing.lg),
            Text(message!, style: AppTypography.bodyMedium),
          ],
        ],
      ),
    );
  }
}
```

### Empty State Components

```dart
// lib/shared/widgets/empty/app_empty_state.dart
class AppEmptyState extends StatelessWidget {
  final IconData icon;
  final String title;
  final String? description;
  final String? actionLabel;
  final VoidCallback? onAction;
  
  const AppEmptyState({
    Key? key,
    required this.icon,
    required this.title,
    this.description,
    this.actionLabel,
    this.onAction,
  }) : super(key: key);
  
  @override
  Widget build(BuildContext context) {
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(AppSpacing.xxl),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Icon(
              icon,
              size: 64,
              color: AppColors.neutral400,
            ),
            const SizedBox(height: AppSpacing.lg),
            Text(
              title,
              style: AppTypography.h4,
              textAlign: TextAlign.center,
            ),
            if (description != null) ...[
              const SizedBox(height: AppSpacing.sm),
              Text(
                description!,
                style: AppTypography.bodyMedium.copyWith(
                  color: AppColors.neutral600,
                ),
                textAlign: TextAlign.center,
              ),
            ],
            if (actionLabel != null && onAction != null) ...[
              const SizedBox(height: AppSpacing.xl),
              PrimaryButton(
                label: actionLabel!,
                onPressed: onAction,
              ),
            ],
          ],
        ),
      ),
    );
  }
}
```

---

## Component Composition Patterns

### Building Blocks Approach

```dart
// Base components
class IconButton extends StatelessWidget { ... }
class Avatar extends StatelessWidget { ... }
class Badge extends StatelessWidget { ... }

// Composed component
class UserListItem extends StatelessWidget {
  final User user;
  final VoidCallback onTap;
  
  @override
  Widget build(BuildContext context) {
    return ListTile(
      leading: Avatar(imageUrl: user.avatarUrl),
      title: Row(
        children: [
          Text(user.name),
          if (user.isPremium) const Badge(text: 'Premium'),
        ],
      ),
      subtitle: Text(user.email),
      trailing: IconButton(
        icon: Icons.chevron_right,
        onPressed: onTap,
      ),
    );
  }
}
```

### Variants Pattern

```dart
// lib/shared/widgets/buttons/button_variants.dart
enum ButtonVariant { primary, secondary, outline, ghost }

class AppButton extends StatelessWidget {
  final String label;
  final VoidCallback? onPressed;
  final ButtonVariant variant;
  
  const AppButton({
    Key? key,
    required this.label,
    this.onPressed,
    this.variant = ButtonVariant.primary,
  }) : super(key: key);
  
  @override
  Widget build(BuildContext context) {
    switch (variant) {
      case ButtonVariant.primary:
        return ElevatedButton(
          onPressed: onPressed,
          child: Text(label),
        );
      case ButtonVariant.secondary:
        return ElevatedButton(
          onPressed: onPressed,
          style: ElevatedButton.styleFrom(
            backgroundColor: AppColors.secondary,
          ),
          child: Text(label),
        );
      case ButtonVariant.outline:
        return OutlinedButton(
          onPressed: onPressed,
          child: Text(label),
        );
      case ButtonVariant.ghost:
        return TextButton(
          onPressed: onPressed,
          child: Text(label),
        );
    }
  }
}
```

---

## Component Documentation

### Using Code Comments

```dart
/// A reusable card component that follows the app's design system.
///
/// This widget provides a consistent card appearance with proper spacing,
/// shadows, and border radius. It can be made interactive by providing [onTap].
///
/// Example:
/// ```dart
/// AppCard(
///   child: Text('Hello World'),
///   onTap: () => print('Card tapped'),
/// )
/// ```
///
/// See also:
/// * [AppColors], which defines the color palette
/// * [AppSpacing], which defines spacing values
class AppCard extends StatelessWidget { ... }
```

### Component Catalog (Storybook)

```dart
// lib/dev/component_catalog.dart
class ComponentCatalog extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Component Catalog')),
      body: ListView(
        children: [
          _Section(
            title: 'Buttons',
            children: [
              PrimaryButton(label: 'Primary', onPressed: () {}),
              SecondaryButton(label: 'Secondary', onPressed: () {}),
              OutlineButton(label: 'Outline', onPressed: () {}),
            ],
          ),
          _Section(
            title: 'Cards',
            children: [
              AppCard(child: Text('Default Card')),
              AppCard(
                child: Text('Interactive Card'),
                onTap: () {},
              ),
            ],
          ),
          // More sections...
        ],
      ),
    );
  }
}
```

---

## Best Practices

### 1. Single Responsibility
Each component should do one thing well:
```dart
// ✅ Good: Specific purpose
class SubmitButton extends StatelessWidget { ... }

// ❌ Bad: Too generic
class GenericButton extends StatelessWidget { ... }
```

### 2. Composition Over Inheritance
```dart
// ✅ Good: Compose from smaller parts
class UserCard extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return AppCard(
      child: Row(
        children: [
          Avatar(user: user),
          UserInfo(user: user),
        ],
      ),
    );
  }
}
```

### 3. Configurable But Opinionated
```dart
// ✅ Good: Sensible defaults, but customizable
class AppButton extends StatelessWidget {
  final ButtonSize size;  // Customizable
  final Color? color;     // Optional override
  
  const AppButton({
    this.size = ButtonSize.medium,  // Default
    this.color,
  });
}
```

### 4. Use const Constructors
```dart
// ✅ Performance optimization
class AppCard extends StatelessWidget {
  const AppCard({Key? key, required this.child}) : super(key: key);
}
```

### 5. Extract Magic Numbers
```dart
// ❌ Bad: Magic numbers
Container(
  padding: EdgeInsets.all(16),
  margin: EdgeInsets.symmetric(vertical: 8),
)

// ✅ Good: Use design tokens
Container(
  padding: EdgeInsets.all(AppSpacing.lg),
  margin: EdgeInsets.symmetric(vertical: AppSpacing.sm),
)
```

---

## Implementing a Design System

### Step-by-Step Guide

1. **Define Design Tokens**
   - Colors, typography, spacing, shadows
   - Get these from your designer or create them

2. **Create Theme Configuration**
   - Set up ThemeData with your tokens
   - Configure component themes

3. **Build Base Components**
   - Buttons, inputs, cards, etc.
   - Follow atomic design principles

4. **Create Composed Components**
   - Combine base components
   - Build feature-specific components

5. **Document Everything**
   - Add code comments
   - Create a component catalog
   - Write usage examples

6. **Enforce Consistency**
   - Code reviews
   - Linting rules
   - Automated tests

---

## Tools and Resources

### Figma to Flutter
- Use Figma design tokens plugins
- Export spacing, colors, typography
- Sync with designers

### Component Libraries
- **flutter_screenutil**: Responsive sizing
- **auto_size_text**: Responsive text
- **flutter_svg**: Vector icons

### Testing Components
```dart
testWidgets('AppButton renders correctly', (tester) async {
  await tester.pumpWidget(
    MaterialApp(
      home: AppButton(label: 'Test', onPressed: () {}),
    ),
  );
  
  expect(find.text('Test'), findsOneWidget);
  expect(find.byType(ElevatedButton), findsOneWidget);
});
```

---

**Remember**: A good design system grows with your app. Start small, iterate, and always prioritize consistency and developer experience!
