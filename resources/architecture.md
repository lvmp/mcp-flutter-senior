# Flutter Architecture Patterns - Senior Developer Guide

## 📐 Architecture Overview

Choosing the right architecture is crucial for maintainability, testability, and scalability of Flutter applications.

---

## Clean Architecture

### The Golden Standard for Flutter Apps

Clean Architecture separates your app into layers with clear dependencies flowing inward.

### Layers (Outside → Inside)

```
┌─────────────────────────────────────┐
│      Presentation Layer             │  ← UI, Widgets, State Management
├─────────────────────────────────────┤
│      Domain Layer                   │  ← Business Logic, Entities, Use Cases
├─────────────────────────────────────┤
│      Data Layer                     │  ← Repositories, Data Sources, Models
└─────────────────────────────────────┘
```

### Structure Example

```
lib/
├── features/
│   └── authentication/
│       ├── data/
│       │   ├── datasources/
│       │   │   ├── auth_local_datasource.dart
│       │   │   └── auth_remote_datasource.dart
│       │   ├── models/
│       │   │   └── user_model.dart
│       │   └── repositories/
│       │       └── auth_repository_impl.dart
│       ├── domain/
│       │   ├── entities/
│       │   │   └── user.dart
│       │   ├── repositories/
│       │   │   └── auth_repository.dart
│       │   └── usecases/
│       │       ├── login.dart
│       │       └── logout.dart
│       └── presentation/
│           ├── bloc/
│           │   └── auth_bloc.dart
│           ├── pages/
│           │   └── login_page.dart
│           └── widgets/
│               └── login_form.dart
```

### Implementation

#### 1. Domain Layer (Core Business Logic)

```dart
// Entity (Pure Dart, no Flutter dependencies)
class User {
  final String id;
  final String email;
  final String name;
  
  const User({required this.id, required this.email, required this.name});
}

// Repository Interface
abstract class AuthRepository {
  Future<Either<Failure, User>> login(String email, String password);
  Future<Either<Failure, void>> logout();
}

// Use Case
class Login {
  final AuthRepository repository;
  
  Login(this.repository);
  
  Future<Either<Failure, User>> call(String email, String password) {
    return repository.login(email, password);
  }
}
```

#### 2. Data Layer

```dart
// Model (extends Entity with JSON serialization)
class UserModel extends User {
  UserModel({required String id, required String email, required String name})
      : super(id: id, email: email, name: name);
  
  factory UserModel.fromJson(Map<String, dynamic> json) => UserModel(
    id: json['id'],
    email: json['email'],
    name: json['name'],
  );
  
  Map<String, dynamic> toJson() => {
    'id': id,
    'email': email,
    'name': name,
  };
}

// Data Source
abstract class AuthRemoteDataSource {
  Future<UserModel> login(String email, String password);
}

class AuthRemoteDataSourceImpl implements AuthRemoteDataSource {
  final http.Client client;
  
  AuthRemoteDataSourceImpl(this.client);
  
  @override
  Future<UserModel> login(String email, String password) async {
    final response = await client.post(
      Uri.parse('https://api.example.com/login'),
      body: {'email': email, 'password': password},
    );
    
    if (response.statusCode == 200) {
      return UserModel.fromJson(json.decode(response.body));
    } else {
      throw ServerException();
    }
  }
}

// Repository Implementation
class AuthRepositoryImpl implements AuthRepository {
  final AuthRemoteDataSource remoteDataSource;
  final AuthLocalDataSource localDataSource;
  final NetworkInfo networkInfo;
  
  AuthRepositoryImpl({
    required this.remoteDataSource,
    required this.localDataSource,
    required this.networkInfo,
  });
  
  @override
  Future<Either<Failure, User>> login(String email, String password) async {
    if (await networkInfo.isConnected) {
      try {
        final user = await remoteDataSource.login(email, password);
        await localDataSource.cacheUser(user);
        return Right(user);
      } on ServerException {
        return Left(ServerFailure());
      }
    } else {
      return Left(NetworkFailure());
    }
  }
}
```

#### 3. Presentation Layer (with BLoC)

```dart
// Events
abstract class AuthEvent {}
class LoginRequested extends AuthEvent {
  final String email;
  final String password;
  LoginRequested(this.email, this.password);
}

// States
abstract class AuthState {}
class AuthInitial extends AuthState {}
class AuthLoading extends AuthState {}
class AuthSuccess extends AuthState {
  final User user;
  AuthSuccess(this.user);
}
class AuthFailure extends AuthState {
  final String message;
  AuthFailure(this.message);
}

// BLoC
class AuthBloc extends Bloc<AuthEvent, AuthState> {
  final Login loginUseCase;
  
  AuthBloc({required this.loginUseCase}) : super(AuthInitial()) {
    on<LoginRequested>(_onLoginRequested);
  }
  
  Future<void> _onLoginRequested(
    LoginRequested event,
    Emitter<AuthState> emit,
  ) async {
    emit(AuthLoading());
    
    final result = await loginUseCase(event.email, event.password);
    
    result.fold(
      (failure) => emit(AuthFailure(failure.message)),
      (user) => emit(AuthSuccess(user)),
    );
  }
}
```

---

## MVVM (Model-View-ViewModel)

### Good for: Provider/Riverpod based apps

```
View ←→ ViewModel ←→ Model
```

### Implementation

```dart
// Model
class User {
  final String id;
  final String name;
  User({required this.id, required this.name});
}

// ViewModel
class UserViewModel extends ChangeNotifier {
  final UserRepository _repository;
  
  User? _user;
  User? get user => _user;
  
  bool _isLoading = false;
  bool get isLoading => _isLoading;
  
  UserViewModel(this._repository);
  
  Future<void> loadUser(String id) async {
    _isLoading = true;
    notifyListeners();
    
    _user = await _repository.getUser(id);
    
    _isLoading = false;
    notifyListeners();
  }
}

// View
class UserPage extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return ChangeNotifierProvider(
      create: (_) => UserViewModel(context.read<UserRepository>()),
      child: Consumer<UserViewModel>(
        builder: (context, viewModel, _) {
          if (viewModel.isLoading) return CircularProgressIndicator();
          if (viewModel.user == null) return Text('No user');
          return Text(viewModel.user!.name);
        },
      ),
    );
  }
}
```

---

## BLoC Pattern

### Business Logic Component

Best for complex state management with clear event-driven architecture.

### Key Concepts

1. **Events**: Input to the BLoC
2. **States**: Output from the BLoC
3. **BLoC**: Transforms events into states

```dart
// Example: Counter BLoC
sealed class CounterEvent {}
class Increment extends CounterEvent {}
class Decrement extends CounterEvent {}

class CounterBloc extends Bloc<CounterEvent, int> {
  CounterBloc() : super(0) {
    on<Increment>((event, emit) => emit(state + 1));
    on<Decrement>((event, emit) => emit(state - 1));
  }
}

// Usage
BlocBuilder<CounterBloc, int>(
  builder: (context, count) => Text('$count'),
)
```

---

## Repository Pattern

### Abstraction for Data Access

```dart
// Abstract Repository
abstract class ProductRepository {
  Future<List<Product>> getProducts();
  Future<Product> getProduct(String id);
  Future<void> saveProduct(Product product);
}

// Implementation
class ProductRepositoryImpl implements ProductRepository {
  final ProductRemoteDataSource remoteDataSource;
  final ProductLocalDataSource localDataSource;
  
  ProductRepositoryImpl(this.remoteDataSource, this.localDataSource);
  
  @override
  Future<List<Product>> getProducts() async {
    try {
      final products = await remoteDataSource.getProducts();
      await localDataSource.cacheProducts(products);
      return products;
    } catch (e) {
      return localDataSource.getCachedProducts();
    }
  }
}
```

---

## Dependency Injection

### GetIt (Service Locator)

```dart
final getIt = GetIt.instance;

void setupDependencies() {
  // Data Sources
  getIt.registerLazySingleton<AuthRemoteDataSource>(
    () => AuthRemoteDataSourceImpl(getIt()),
  );
  
  // Repositories
  getIt.registerLazySingleton<AuthRepository>(
    () => AuthRepositoryImpl(remoteDataSource: getIt()),
  );
  
  // Use Cases
  getIt.registerLazySingleton(() => Login(getIt()));
  
  // BLoCs
  getIt.registerFactory(() => AuthBloc(loginUseCase: getIt()));
}

// Usage
final authBloc = getIt<AuthBloc>();
```

### Riverpod DI

```dart
final authRepositoryProvider = Provider<AuthRepository>((ref) {
  return AuthRepositoryImpl(
    remoteDataSource: ref.watch(authRemoteDataSourceProvider),
  );
});

final loginUseCaseProvider = Provider<Login>((ref) {
  return Login(ref.watch(authRepositoryProvider));
});
```

---

## Modularization

### Feature Modules

Organize large apps into independent modules.

```
packages/
├── core/
│   └── lib/
│       ├── error/
│       ├── network/
│       └── utils/
├── authentication/
│   └── lib/
│       └── authentication.dart
└── products/
    └── lib/
        └── products.dart

lib/
└── app/
    └── main.dart
```

### Benefits
- Independent development
- Reusability
- Clear boundaries
- Easier testing

---

## Domain-Driven Design (DDD)

### Concepts in Flutter

```dart
// Value Objects
class Email {
  final String value;
  
  Email(this.value) {
    if (!_isValid(value)) throw InvalidEmailException();
  }
  
  bool _isValid(String email) => email.contains('@');
}

// Entities
class Order {
  final OrderId id;
  final List<OrderItem> items;
  final Money totalAmount;
  
  Order({required this.id, required this.items, required this.totalAmount});
  
  void addItem(OrderItem item) {
    items.add(item);
    // Recalculate totalAmount
  }
}

// Aggregates
class ShoppingCart {
  final CartId id;
  final List<CartItem> _items = [];
  
  void addProduct(Product product, int quantity) {
    final item = CartItem(product: product, quantity: quantity);
    _items.add(item);
  }
  
  Money get total => _items.fold(
    Money.zero(),
    (sum, item) => sum + item.price,
  );
}
```

---

## Best Practices

### 1. Choose Based on App Size
- **Small apps**: Simple state management (Provider)
- **Medium apps**: MVVM + Riverpod
- **Large apps**: Clean Architecture + BLoC

### 2. Keep Business Logic Separate
- No Flutter imports in domain layer
- Pure Dart for entities and use cases

### 3. Use Abstractions
- Repository pattern for data access
- Dependency injection for loose coupling

### 4. Test Each Layer
```dart
// Unit test use cases
test('should login user with valid credentials', () async {
  when(mockRepository.login(any, any))
      .thenAnswer((_) async => Right(testUser));
  
  final result = await usecase('email', 'password');
  
  expect(result, Right(testUser));
});
```

### 5. Consistent Naming
- `*Bloc` for BLoCs
- `*ViewModel` for view models
- `*Repository` for repositories
- `*DataSource` for data sources

---

**Remember**: Architecture is about making your app maintainable and testable, not about following rules blindly. Choose what fits your needs!
