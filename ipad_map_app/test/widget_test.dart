import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:ipad_map_app/main.dart';

void main() {
  Widget host() => MaterialApp(
        home: MapScreen(
          mapBuilder: (initialPosition, onMapCreated) =>
              const SizedBox.expand(key: Key('fake-map')),
        ),
      );

  testWidgets('MapScreen shows title and city buttons',
      (WidgetTester tester) async {
    await tester.pumpWidget(host());

    expect(find.text('Chris Mega Maps App'), findsOneWidget);
    expect(find.widgetWithText(ElevatedButton, 'London'), findsOneWidget);
    expect(find.widgetWithText(ElevatedButton, 'Paris'), findsOneWidget);
    expect(find.byKey(const Key('fake-map')), findsOneWidget);
  });
}
