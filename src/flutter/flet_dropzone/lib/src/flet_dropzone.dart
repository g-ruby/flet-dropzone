import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:flet/flet.dart';
import 'package:desktop_drop/desktop_drop.dart';
import 'package:cross_file/cross_file.dart';

class DropzoneControl extends StatefulWidget {
  final Control? parent;
  final Control control;
  final List<Widget> children;
  final bool parentDisabled;
  final bool parentAdaptive;
  final ControlBackend backend;

  const DropzoneControl({
    Key? key,
    this.parent,
    required this.control,
    required this.children,
    required this.parentDisabled,
    required this.parentAdaptive,
    required this.backend,
  }) : super(key: key);

  @override
  _DropzoneControlState createState() => _DropzoneControlState();
}

class _DropzoneControlState extends State<DropzoneControl> {
  bool _dragging = false;

  @override
  Widget build(BuildContext context) {
    // Получаем свойства через новый API
    bool disabled = widget.control.attrBool("disabled", false)! || widget.parentDisabled;
    bool visible = widget.control.attrBool("visible", true)!;

    if (!visible) return const SizedBox.shrink();

    // Берем первый дочерний элемент или заглушку
    Widget content = widget.children.isNotEmpty 
        ? widget.children.first 
        : Container(height: 100, color: Colors.transparent);

    if (disabled) return content;

    return DropTarget(
      onDragDone: (detail) async {
        List<Map<String, dynamic>> filesData = [];
        for (final XFile file in detail.files) {
          filesData.add({
            "name": file.name,
            "path": file.path, // На Windows это полный путь
            "size": await file.length(),
            "type": file.mimeType ?? "" 
          });
        }
        
        // Отправляем JSON в Python
        widget.backend.triggerControlEvent(
          widget.control.id, 
          "dropped", 
          jsonEncode({"files": filesData})
        );
      },
      onDragEntered: (detail) {
        setState(() => _dragging = true);
        widget.backend.triggerControlEvent(widget.control.id, "entered", "");
      },
      onDragExited: (detail) {
        setState(() => _dragging = false);
        widget.backend.triggerControlEvent(widget.control.id, "exited", "");
      },
      child: content,
    );
  }
}