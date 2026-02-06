# Flutter Testing Guide - Senior Developer

## 🧪 Testing Strategy Overview

A comprehensive testing strategy includes:
1. **Unit Tests** - Test individual functions/classes
2. **Widget Tests** - Test UI components
3. **Integration Tests** - Test complete user flows
4. **Golden Tests** - Visual regression testing

---

## Unit Testing

### Setup

```yaml
# pubspec.yaml
dev_dependencies:
  flutter_test:
    sdk: flutter
  mockito: ^5.4.0
  build_runner: ^2.4.0
```

### Basic Unit Test

```dart
// test/utils/validator_test.dart
import 'package:flutter_test/flutter_test.dart';
import 'package:your_app/utils/validator.dart';

void main() {
  group('EmailValidator', () {
    test('returns true for valid email', () {
      expect(EmailValidator.isValid('test@example.com'), true);
    });
    
    test('returns false for invalid email', () {
      expect(EmailValidator.isValid('invalid-email'), false);
    });
    
    test('returns false for empty string', () {
      expect(EmailValidator.isValid(''), false);
    });
  });
}
```

### Testing with Mocks (Mockito)

```dart
// lib/repositories/user_repository.dart
abstract class UserRepository {
  Future<User> getUser(String id);
}

// Generate mocks
// test/repositories/user_repository_test.dart
import 'package:mockito/annotations.dart';
import 'package:mockito/mockito.dart';
import 'package:flutter_test/flutter_test.dart';

@GenerateMocks([UserRepository])
import 'user_repository_test.mocks.dart';

void main() {
  late MockUserRepository mockRepository;
  
  setUp(() {
    mockRepository = MockUserRepository();
  });
  
  test('should return user when repository call is successful', () async {
    // Arrange
    final testUser = User(id: '1', name: 'John');
    when(mockRepository.getUser('1'))
        .thenAnswer((_) async => testUser);
    
    // Act
    final result = await mockRepository.getUser('1');
    
    // Assert
    expect(result, testUser);
    verify(mockRepository.getUser('1')).called(1);
  });
}
```

### Generate Mocks

```bash
flutter pub run build_runner build
```

### Testing BLoC

```dart
// test/bloc/counter_bloc_test.dart
import 'package:bloc_test/bloc_test.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  group('CounterBloc', () {
    late CounterBloc counterBloc;
    
    setUp(() {
      counterBloc = CounterBloc();
    });
    
    tearDown(() {
      counterBloc.close();
    });
    
    test('initial state is 0', () {
      expect(counterBloc.state, 0);
    });
    
    blocTest<CounterBloc, int>(
      'emits [1] when Increment is added',
      build: () => CounterBloc(),
      act: (bloc) => bloc.add(Increment()),
      expect: () => [1],
    );
    
    blocTest<CounterBloc, int>(
      'emits [1, 2, 3] when Increment is added 3 times',
      build: () => CounterBloc(),
      act: (bloc) => bloc
        ..add(Increment())
        ..add(Increment())
        ..add(Increment()),
      expect: () => [1, 2, 3],
    );
  });
}
```

### Testing Use Cases

```dart
// test/domain/usecases/login_test.dart
void main() {
  late Login usecase;
  late MockAuthRepository mockRepository;
  
  setUp(() {
    mockRepository = MockAuthRepository();
    usecase = Login(mockRepository);
  });
  
  test('should call repository with correct parameters', () async {
    // Arrange
    when(mockRepository.login(any, any))
        .thenAnswer((_) async => Right(testUser));
    
    // Act
    await usecase('email@test.com', 'password123');
    
    // Assert
    verify(mockRepository.login('email@test.com', 'password123'));
  });
  
  test('should return User when login is successful', () async {
    // Arrange
    when(mockRepository.login(any, any))
        .thenAnswer((_) async => Right(testUser));
    
    // Act
    final result = await usecase('email@test.com', 'password123');
    
    // Assert
    expect(result, Right(testUser));
  });
  
  test('should return Failure when login fails', () async {
    // Arrange
    when(mockRepository.login(any, any))
        .thenAnswer((_) async => Left(ServerFailure()));
    
    // Act
    final result = await usecase('wrong@test.com', 'wrong');
    
    // Assert
    expect(result, Left(ServerFailure()));
  });
}
```

---

## Widget Testing

### Basic Widget Test

```dart
// test/widgets/counter_widget_test.dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  testWidgets('Counter increments smoke test', (WidgetTester tester) async {
    // Build our app and trigger a frame
    await tester.pumpWidget(MyApp());
    
    // Verify initial state
    expect(find.text('0'), findsOneWidget);
    expect(find.text('1'), findsNothing);
    
    // Tap the '+' icon and trigger a frame
    await tester.tap(find.byIcon(Icons.add));
    await tester.pump();
    
    // Verify that counter has incremented
    expect(find.text('0'), findsNothing);
    expect(find.text('1'), findsOneWidget);
  });
}
```

### Testing with Dependencies

```dart
testWidgets('displays user name from repository', (WidgetTester tester) async {
  // Arrange
  final mockRepository = MockUserRepository();
  when(mockRepository.getUser('1'))
      .thenAnswer((_) async => User(id: '1', name: 'John Doe'));
  
  // Build widget with dependency
  await tester.pumpWidget(
    MaterialApp(
      home: RepositoryProvider<UserRepository>.value(
        value: mockRepository,
        child: UserProfilePage(userId: '1'),
      ),
    ),
  );
  
  // Wait for async operations
  await tester.pumpAndSettle();
  
  // Assert
  expect(find.text('John Doe'), findsOneWidget);
});
```

### Finding Widgets

```dart
// Find by text
find.text('Hello');

// Find by key
find.byKey(Key('my_widget'));

// Find by type
find.byType(ElevatedButton);

// Find by icon
find.byIcon(Icons.home);

// Find descendants
find.descendant(of: find.byType(Container), matching: find.text('Child'));

// Find ancestor
find.ancestor(of: find.text('Child'), matching: find.byType(Container));
```

### Interacting with Widgets

```dart
// Tap
await tester.tap(find.byIcon(Icons.add));

// Enter text
await tester.enterText(find.byType(TextField), 'Hello World');

// Drag
await tester.drag(find.byType(ListView), Offset(0, -200));

// Long press
await tester.longPress(find.byType(ListTile));

// Pump (rebuild once)
await tester.pump();

// Pump and settle (wait for animations)
await tester.pumpAndSettle();

// Pump with duration
await tester.pump(Duration(seconds: 1));
```

---

## Integration Testing

### Setup

```yaml
# pubspec.yaml
dev_dependencies:
  integration_test:
    sdk: flutter
  flutter_test:
    sdk: flutter
```

### Create Integration Test

```dart
// integration_test/app_test.dart
import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:your_app/main.dart' as app;

void main() {
  IntegrationTestWidgetsFlutterBinding.ensureInitialized();
  
  group('end-to-end test', () {
    testWidgets('complete login flow', (tester) async {
      // Start app
      app.main();
      await tester.pumpAndSettle();
      
      // Navigate to login
      await tester.tap(find.text('Login'));
      await tester.pumpAndSettle();
      
      // Enter credentials
      await tester.enterText(
        find.byKey(Key('email_field')),
        'test@example.com',
      );
      await tester.enterText(
        find.byKey(Key('password_field')),
        'password123',
      );
      
      // Submit login
      await tester.tap(find.byKey(Key('login_button')));
      await tester.pumpAndSettle();
      
      // Verify successful login
      expect(find.text('Welcome'), findsOneWidget);
    });
  });
}
```

### Run Integration Tests

```bash
# Run on connected device
flutter test integration_test/app_test.dart

# Run on specific device
flutter test integration_test/app_test.dart -d chrome
```

---

## Golden Tests (Visual Regression)

### Setup

```yaml
dev_dependencies:
  golden_toolkit: ^0.15.0
```

### Create Golden Test

```dart
// test/golden/button_test.dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:golden_toolkit/golden_toolkit.dart';

void main() {
  testGoldens('PrimaryButton golden test', (tester) async {
    final builder = DeviceBuilder()
      ..overrideDevicesForAllScenarios(devices: [
        Device.phone,
        Device.iphone11,
        Device.tabletPortrait,
      ])
      ..addScenario(
        widget: PrimaryButton(
          text: 'Click Me',
          onPressed: () {},
        ),
        name: 'default state',
      )
      ..addScenario(
        widget: PrimaryButton(
          text: 'Disabled',
          onPressed: null,
        ),
        name: 'disabled state',
      );
    
    await tester.pumpDeviceBuilder(builder);
    
    await screenMatchesGolden(tester, 'primary_button');
  });
}
```

### Generate Golden Files

```bash
flutter test --update-goldens
```

### Compare with Goldens

```bash
flutter test
```

---

## Test Coverage

### Generate Coverage Report

```bash
flutter test --coverage

# View coverage in browser (requires lcov)
genhtml coverage/lcov.info -o coverage/html
open coverage/html/index.html
```

### Coverage in CI/CD

```yaml
# GitHub Actions
- name: Run tests with coverage
  run: flutter test --coverage

- name: Upload coverage to Codecov
  uses: codecov/codecov-action@v3
  with:
    files: ./coverage/lcov.info
```

---

## Test-Driven Development (TDD)

### Red-Green-Refactor Cycle

1. **Red**: Write a failing test
2. **Green**: Write minimal code to pass
3. **Refactor**: Improve code while keeping tests green

### Example

```dart
// 1. RED: Write failing test
test('should add two numbers', () {
  final calculator = Calculator();
  expect(calculator.add(2, 3), 5);
});

// 2. GREEN: Minimal implementation
class Calculator {
  int add(int a, int b) => a + b;
}

// 3. REFACTOR: Improve if needed
class Calculator {
  T add<T extends num>(T a, T b) => (a + b) as T;
}
```

---

## Best Practices

### 1. Test Naming Convention
```dart
// Pattern: should_expectedBehavior_when_stateUnderTest
test('should return true when email is valid', () {});
test('should throw exception when user not found', () {});
```

### 2. Arrange-Act-Assert (AAA) Pattern
```dart
test('example test', () {
  // Arrange: Setup test data
  final calculator = Calculator();
  final a = 5, b = 3;
  
  // Act: Execute the function
  final result = calculator.add(a, b);
  
  // Assert: Verify the result
  expect(result, 8);
});
```

### 3. Use setUp and tearDown
```dart
group('UserService', () {
  late UserService service;
  late MockDatabase mockDb;
  
  setUp(() {
    mockDb = MockDatabase();
    service = UserService(mockDb);
  });
  
  tearDown(() {
    service.dispose();
  });
  
  test('example test', () {
    // Test code
  });
});
```

### 4. Keep Tests Independent
- Each test should be able to run alone
- Don't rely on test execution order
- Clean up after each test

### 5. Test One Thing at a Time
```dart
// ❌ Bad: Testing multiple things
test('user creation and validation', () {
  final user = createUser();
  expect(user.name, 'John');
  expect(validateEmail(user.email), true);
});

// ✅ Good: Separate tests
test('creates user with correct name', () {
  final user = createUser();
  expect(user.name, 'John');
});

test('validates email correctly', () {
  expect(validateEmail('test@example.com'), true);
});
```

### 6. Aim for High Coverage
- Minimum 80% coverage for critical code
- 100% for business logic
- Lower priority for UI code

### 7. Test Edge Cases
```dart
group('divide', () {
  test('returns correct result for normal division', () {
    expect(divide(10, 2), 5);
  });
  
  test('throws error when dividing by zero', () {
    expect(() => divide(10, 0), throwsException);
  });
  
  test('handles negative numbers', () {
    expect(divide(-10, 2), -5);
  });
  
  test('handles decimal results', () {
    expect(divide(5, 2), 2.5);
  });
});
```

---

## Performance Testing

```dart
testWidgets('ListView performance test', (tester) async {
  await tester.pumpWidget(MyApp());
  
  // Measure frame build time
  await tester.binding.traceAction(() async {
    await tester.drag(find.byType(ListView), Offset(0, -500));
    await tester.pumpAndSettle();
  });
  
  // Check for janky frames (>16ms)
  final summary = tester.binding.renderViewElement!.owner!.debugStatistics!;
  expect(summary.totalFrameCount, lessThan(100));
});
```

---

## Continuous Testing in CI/CD

```yaml
# .github/workflows/test.yml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: subosito/flutter-action@v2
      
      - name: Install dependencies
        run: flutter pub get
      
      - name: Run analyzer
        run: flutter analyze
      
      - name: Run unit tests
        run: flutter test --coverage
      
      - name: Run integration tests
        run: flutter test integration_test
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3
```

---

**Remember**: Tests are documentation. Write them clearly so others (and future you) can understand what the code does!
