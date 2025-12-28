import 'package:flet/flet.dart';
import 'package:flutter/widgets.dart';

// Убедись, что файл dropzone.dart лежит рядом с extension.dart в папке src
import 'flet_dropzone.dart';

Widget? createDropzoneControl(CreateControlArgs args) {
  if (args.control.type == "Dropzone") {
    return DropzoneControl(args: args);
  }
  return null;
}