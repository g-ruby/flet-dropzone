import 'dart:convert';
import 'package:flet/flet.dart';
import 'package:flutter/widgets.dart';
import 'package:desktop_drop/desktop_drop.dart';

class DropzoneControl extends StatelessWidget {
  final CreateControlArgs args;

  const DropzoneControl({super.key, required this.args});

  @override
  Widget build(BuildContext context) {
    debugPrint("Dropzone build: ${args.control.id}");

    Widget? content;
    var childIds = args.control.childIds;
    
    if (childIds.isNotEmpty) {
      // В новой версии Flet функция createControl требует 3 аргумента
      content = createControl(
        args.control, 
        childIds.first, 
        args.control.isDisabled
      );
    }

    content ??= const SizedBox.shrink();

    return DropTarget(
      onDragEntered: (details) {
        // Метод отправки событий тоже изменился: используем backend
        args.backend.triggerControlEvent(args.control.id, "enter", "");
      },
      onDragExited: (details) {
        args.backend.triggerControlEvent(args.control.id, "leave", "");
      },
      onDragDone: (details) {
        List<String> paths = details.files.map((file) => file.path).toList();
        String jsonPaths = jsonEncode(paths);
        debugPrint("Dropped files: $jsonPaths");
        
        args.backend.triggerControlEvent(args.control.id, "drop", jsonPaths);
      },
      child: content,
    );
  }
}