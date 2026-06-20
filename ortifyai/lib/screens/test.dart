import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';

class ORTTest extends StatefulWidget {
  @override
  _ORTTestState createState() => _ORTTestState();
}

class _ORTTestState extends State<ORTTest> {
  List<dynamic> _questions = [];
  int _currentIndex = 0;
  int _score = 0;
  bool _isLoading = true;
  String _errorMessage = '';
  bool _isQuizFinished = false;

  @override
  void initState() {
    super.initState();
    _loadQuestions();
  }

  void _loadQuestions() async {
    try {
      final response = await http.get(Uri.parse('http://127.0.0.1:8000/questions'));
      if (response.statusCode == 200) {
        setState(() {
          _questions = jsonDecode(utf8.decode(response.bodyBytes));
          _isLoading = false;
        });
      } else {
        setState(() {
          _errorMessage = 'Ошибка сервера: ${response.statusCode}';
          _isLoading = false;
        });
      }
    } catch (e) {
      setState(() {
        _errorMessage = 'Ошибка подключения к бэкенду';
        _isLoading = false;
      });
    }
  }

  void _checkAnswer(int selectedIndex, int correctIndex) {
    if (selectedIndex == correctIndex) {
      _score++;
    }

    setState(() {
      if (_currentIndex < _questions.length - 1) {
        _currentIndex++;
      } else {
        _isQuizFinished = true;
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    if (_isLoading) return Scaffold(body: Center(child: CircularProgressIndicator()));
    if (_errorMessage.isNotEmpty) return Scaffold(body: Center(child: Text(_errorMessage, style: TextStyle(fontSize: 18, color: Colors.red))));
    if (_questions.isEmpty) return Scaffold(body: Center(child: Text("Вопросы не найдены")));

    // Если тест завершен, возвращаем чистый красивый макет результатов
    if (_isQuizFinished) {
      return Scaffold(
        appBar: AppBar(
          title: Text("Результаты теста"),
          backgroundColor: Colors.blueAccent,
          automaticallyImplyLeading: false, // Убираем стрелочку назад во время результатов
        ),
        body: Center(
          child: Padding(
            padding: const EdgeInsets.all(24.0),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Icon(Icons.emoji_events, size: 90, color: Colors.amber),
                SizedBox(height: 20),
                Text(
                  "Вы прошли тестирование!",
                  style: TextStyle(fontSize: 26, fontWeight: FontWeight.bold),
                ),
                SizedBox(height: 14),
                // Счётчик теперь железно отобразится по центру экрана
                Container(
                  padding: EdgeInsets.symmetric(horizontal: 24, vertical: 12),
                  decoration: BoxDecoration(
                    color: Colors.green[50],
                    borderRadius: BorderRadius.circular(12),
                    border: Border.all(color: Colors.green.shade200),
                  ),
                  child: Text(
                    "Правильных ответов: $_score из ${_questions.length}",
                    style: TextStyle(fontSize: 22, color: Colors.green[800], fontWeight: FontWeight.bold),
                  ),
                ),
                SizedBox(height: 40),
                ElevatedButton.icon(
                  style: ElevatedButton.styleFrom(
                    backgroundColor: Colors.blueAccent,
                    foregroundColor: Colors.white,
                    padding: EdgeInsets.symmetric(horizontal: 32, vertical: 16),
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                  ),
                  icon: Icon(Icons.refresh),
                  label: Text("Пройти заново", style: TextStyle(fontSize: 18)),
                  onPressed: () {
                    setState(() {
                      _currentIndex = 0;
                      _score = 0;
                      _isQuizFinished = false;
                    });
                  },
                )
              ],
            ),
          ),
        ),
      );
    }

    final currentQuestion = _questions[_currentIndex];
    final int correctIndex = currentQuestion['correctIndex'] ?? 0;
    final answersList = currentQuestion['answers'] as List<dynamic>;

    return Scaffold(
      appBar: AppBar(
        title: Text("ОРТ Тестирование (${_currentIndex + 1}/${_questions.length})"),
        backgroundColor: Colors.blueAccent,
      ),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              "Текущий счет: $_score",
              style: TextStyle(fontSize: 14, color: Colors.grey[600], fontWeight: FontWeight.w500),
            ),
            SizedBox(height: 12),
            Text(
              "Вопрос ${_currentIndex + 1}: ${currentQuestion['question']}",
              style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold),
            ),
            SizedBox(height: 24),
            ...List.generate(answersList.length, (index) {
              final answerText = answersList[index].toString();
              return Container(
                width: double.infinity,
                margin: EdgeInsets.symmetric(vertical: 6),
                child: ElevatedButton(
                  style: ElevatedButton.styleFrom(
                    padding: EdgeInsets.symmetric(vertical: 16),
                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                  ),
                  onPressed: () => _checkAnswer(index, correctIndex),
                  child: Text(
                    answerText,
                    style: TextStyle(fontSize: 16, fontWeight: FontWeight.w500),
                  ),
                ),
              );
            }),
          ],
        ),
      ),
    );
  }
}