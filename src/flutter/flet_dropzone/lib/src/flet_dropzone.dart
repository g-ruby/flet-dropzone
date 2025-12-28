import 'dart:convert';
import 'package:flet/flet.dart';
import 'package:flutter/widgets.dart';
import 'package:desktop_drop/desktop_drop.dart';
import 'package:cross_file/cross_file.dart';

class DropzoneControl extends FletControl {
  DropzoneControl({super.parent, required super.control});

  @override
  Widget build(BuildContext context) {
    debugPrint("Dropzone build: ${control.id}");

    // 1. Получаем дочерний виджет (content из Python), который мы оборачиваем.
    // Flet сохраняет детей в control.childIds. Берем первый (и единственный).
    Widget? content;
    var childIds = control.childIds;
    if (childIds.isNotEmpty) {
      // createControl - это метод Flet, который рекурсивно строит виджеты
      content = createControl(control, childIds.first, disabled);
    }

    // Если контента нет, возвращаем пустой контейнер или ошибку
    if (content == null) {
      return const SizedBox.shrink();
    }

    // 2. Оборачиваем контент в DropTarget
    return DropTarget(
      // Когда файлы вошли в зону
      onDragEntered: (details) {
        control.server.sendControlEvent(control.id, "enter", "");
      },
      // Когда файлы покинули зону
      onDragExited: (details) {
        control.server.sendControlEvent(control.id, "leave", "");
      },
      // Самое главное: когда файлы бросили
      onDragDone: (details) async {
        // details.files - это список XFile
        // Мы извлекаем пути к файлам
        List<String> paths = details.files.map((file) => file.path).toList();
        
        // Сериализуем список путей в JSON, чтобы отправить в Python
        String jsonPaths = jsonEncode(paths);
        
        debugPrint("Dropped files: $jsonPaths");

        // Отправляем событие "drop" с данными
        control.server.sendControlEvent(control.id, "drop", jsonPaths);
      },
      child: content,
    );
  }
}