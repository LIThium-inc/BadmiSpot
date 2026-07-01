import 'package:dio/dio.dart';

class ApiClient {
  ApiClient({
    required String baseUrl,
    List<Interceptor> interceptors = const [],
  }) : dio = Dio(
          BaseOptions(
            baseUrl: baseUrl,
            connectTimeout: const Duration(seconds: 15),
            receiveTimeout: const Duration(seconds: 20),
            sendTimeout: const Duration(seconds: 20),
            headers: const {'Content-Type': 'application/json'},
          ),
        ) {
    dio.interceptors.addAll(interceptors);
  }

  final Dio dio;
}

