import 'package:flet/flet.dart';
import 'dropzone.dart';

class Extension extends FletExtension {
  @override
  // Обратите внимание: createControl, а не createService!
  FletControl? createControl(Control control, FletControl? parent) {
    if (control.type == "Dropzone") {
      return DropzoneControl(parent: parent, control: control);
    }
    return null;
  }
}