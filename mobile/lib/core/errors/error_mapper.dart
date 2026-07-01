import 'package:dio/dio.dart';

import 'app_exception.dart';

class ErrorMapper {
  static AppException fromDio(Object error) {
    if (error is DioException) {
      final message = error.message ?? 'Network error';
      return AppException(message, code: error.type.name);
    }
    return AppException('Unexpected error');
  }
}

