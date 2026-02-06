# Flutter Best Practices - Senior Developer Guide

## 📋 Table of Contents
- [Clean Code Principles](#clean-code-principles)
- [State Management](#state-management)
- [Project Structure](#project-structure)
- [Null Safety & Type Safety](#null-safety--type-safety)
- [Performance Optimization](#performance-optimization)
- [Accessibility](#accessibility)
- [Code Quality](#code-quality)

---

## Clean Code Principles

### SOLID Principles in Flutter

#### Single Responsibility Principle (SRP)
- Each widget, class, or function should have one clear purpose
- Separate UI logic from business logic
- Example:
```dart
// ❌ Bad: Widget doing too much
class UserProfile extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    final user = fetchUserFromDatabase(); // Business logic in widget!
    return Column(children: [Text(user.name)]);
  }
}

// ✅ Good: Separation of concerns
class UserProfile extends StatelessWidget {
  final User user;
  const UserProfile({required this.user});
  
  @override
  Widget build(BuildContext context) {
    return Column(children: [Text(user.name)]);
  }
}
```

#### Dependency Inversion Principle (DIP)
- Depend on abstractions, not implementations
- Use interfaces/abstract classes for repositories and services
```dart
// ✅ Good: Abstract repository
abstract class UserRepository {
  Future<User> getUser(String id);
}

class FirebaseUserRepository implements UserRepository {
  @override
  Future<User> getUser(String id) async {
    // Firebase implementation
  }
}
```

### DRY (Don't Repeat Yourself)
- Extract reusable widgets
- Create custom helper functions
- Use mixins for shared behavior

```dart
// ✅ Extract reusable components
class AppButton extends StatelessWidget {
  final String label;
  final VoidCallback onPressed;
  
  const AppButton({required this.label, required this.onPressed});
  
  @override
  Widget build(BuildContext context) {
    return ElevatedButton(onPressed: onPressed, child: Text(label));
  }
}
```

---

## State Management

### Choose the Right Solution

#### Provider (Simple to Medium Apps)
- Good for: Beginners, small to medium apps
- Pros: Simple, built-in, easy to learn
- Cons: Can become messy in large apps

```dart
class CounterProvider extends ChangeNotifier {
  int _count = 0;
  int get count => _count;
  
  void increment() {
    _count++;
    notifyListeners();
  }
}

// Usage
ChangeNotifierProvider(
  create: (_) => CounterProvider(),
  child: MyApp(),
)
```

#### Riverpod (Medium to Large Apps)
- Good for: Modern apps, compile-time safety
- Pros: Type-safe, testable, no BuildContext needed
- Cons: Learning curve

```dart
final counterProvider = StateNotifierProvider<CounterNotifier, int>((ref) {
  return CounterNotifier();
});

class CounterNotifier extends StateNotifier<int> {
  CounterNotifier() : super(0);
  
  void increment() => state++;
}
```

#### Bloc (Large Enterprise Apps)
- Good for: Complex state, predictable state changes
- Pros: Testable, scalable, clear separation
- Cons: Boilerplate code

```dart
class CounterBloc extends Bloc<CounterEvent, int> {
  CounterBloc() : super(0) {
    on<Increment>((event, emit) => emit(state + 1));
  }
}
```

### Best Practices for State Management
1. **Keep state immutable** - Use `final` fields in state classes
2. **Minimize widget rebuilds** - Use `const` constructors when possible
3. **Separate UI from logic** - Business logic should not be in widgets
4. **Use computed properties** - Derive values instead of storing them

---

## Project Structure

### Feature-First Organization (Recommended)

```
lib/
├── core/
│   ├── constants/
│   ├── extensions/
│   ├── theme/
│   └── utils/
├── features/
│   ├── authentication/
│   │   ├── data/
│   │   │   ├── models/
│   │   │   ├── repositories/
│   │   │   └── datasources/
│   │   ├── domain/
│   │   │   ├── entities/
│   │   │   ├── repositories/
│   │   │   └── usecases/
│   │   └── presentation/
│   │       ├── pages/
│   │       ├── widgets/
│   │       └── bloc/
│   └── profile/
│       └── ...
├── shared/
│   ├── widgets/
│   └── services/
└── main.dart
```

### Naming Conventions
- **Files**: `lowercase_with_underscores.dart`
- **Classes**: `PascalCase`
- **Variables/Functions**: `camelCase`
- **Constants**: `kConstantName` or `SCREAMING_SNAKE_CASE`
- **Private members**: `_prefixWithUnderscore`

---

## Null Safety & Type Safety

### Best Practices
```dart
// ✅ Use late for guaranteed initialization
late final String userId;

// ✅ Use nullable types when appropriate
String? optionalName;

// ✅ Use null-aware operators
final name = user?.name ?? 'Guest';

// ✅ Use assert for required parameters
class User {
  final String name;
  User({required this.name}) : assert(name.isNotEmpty);
}

// ❌ Avoid using ! (bang operator) unless absolutely certain
// final user = maybeUser!; // Dangerous!

// ✅ Better: Use proper null checking
if (maybeUser != null) {
  final user = maybeUser;
  // Use user safely
}
```

---

## Performance Optimization

### Widget Optimization

#### 1. Use `const` Constructors
```dart
// ✅ Const widgets are cached and reused
const Text('Hello');
const Icon(Icons.home);
```

#### 2. Avoid Rebuilding Large Widgets
```dart
// ✅ Extract static content to const widgets
class MyPage extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        const _Header(), // Won't rebuild on state changes
        DynamicContent(),
      ],
    );
  }
}
```

#### 3. Use ListView.builder for Long Lists
```dart
// ✅ Lazy loading for performance
ListView.builder(
  itemCount: items.length,
  itemBuilder: (context, index) => ItemWidget(items[index]),
)

// ❌ Avoid: Creates all widgets at once
ListView(children: items.map((e) => ItemWidget(e)).toList())
```

#### 4. Implement RepaintBoundary for Complex UI
```dart
RepaintBoundary(
  child: ComplexAnimatedWidget(),
)
```

### Image Optimization
```dart
// ✅ Use caching
CachedNetworkImage(imageUrl: url)

// ✅ Specify image dimensions
Image.network(url, width: 100, height: 100)

// ✅ Use appropriate image formats (WebP)
```

### Async Best Practices
```dart
// ✅ Use FutureBuilder/StreamBuilder
FutureBuilder<User>(
  future: fetchUser(),
  builder: (context, snapshot) {
    if (snapshot.hasData) return UserWidget(snapshot.data!);
    return CircularProgressIndicator();
  },
)

// ✅ Handle errors properly
try {
  await riskyOperation();
} on NetworkException catch (e) {
  // Handle network errors
} catch (e) {
  // Handle other errors
}
```

---

## Accessibility

### Make Your App Accessible

#### 1. Semantic Labels
```dart
// ✅ Add semantics for screen readers
Semantics(
  label: 'Add to cart',
  child: IconButton(icon: Icon(Icons.add_shopping_cart)),
)
```

#### 2. Color Contrast
- Ensure text has sufficient contrast (WCAG AA: 4.5:1)
- Don't rely solely on color to convey information

#### 3. Touch Targets
```dart
// ✅ Minimum 48x48 logical pixels
SizedBox(
  width: 48,
  height: 48,
  child: IconButton(icon: Icon(Icons.menu)),
)
```

#### 4. Dynamic Text Sizing
```dart
// ✅ Respect user's text size preferences
Text('Hello', style: Theme.of(context).textTheme.bodyLarge)
```

---

## Code Quality

### Linting
```yaml
# analysis_options.yaml
include: package:flutter_lints/flutter.yaml

linter:
  rules:
    - always_declare_return_types
    - prefer_const_constructors
    - prefer_final_fields
    - avoid_print
    - require_trailing_commas
```

### Documentation
```dart
/// Fetches user data from the remote server.
///
/// Throws [NetworkException] if the network request fails.
/// Returns a [User] object if successful.
Future<User> fetchUser(String id) async {
  // Implementation
}
```

### Error Handling
```dart
// ✅ Create custom exceptions
class NetworkException implements Exception {
  final String message;
  NetworkException(this.message);
}

// ✅ Use Either type for error handling
Either<Failure, User> result = await repository.getUser();
result.fold(
  (failure) => showError(failure.message),
  (user) => showUser(user),
);
```

### Testing
- Write unit tests for business logic
- Write widget tests for UI components
- Aim for >80% code coverage on critical paths

---

## Additional Tips

### Always Use Version Control
- Commit frequently with meaningful messages
- Use feature branches
- Review code before merging

### Keep Dependencies Updated
```bash
flutter pub outdated
flutter pub upgrade
```

### Use Code Generation
- `freezed` for immutable models
- `json_serializable` for JSON parsing
- `build_runner` for code generation

### Security
- Never commit API keys or secrets
- Use environment variables
- Implement certificate pinning for sensitive apps
- Validate user input

### Internationalization (i18n)
```dart
// Use flutter_localizations
MaterialApp(
  localizationsDelegates: AppLocalizations.localizationsDelegates,
  supportedLocales: AppLocalizations.supportedLocales,
)
```

---

**Remember**: Good code is not just working code—it's maintainable, testable, and understandable by other developers!
