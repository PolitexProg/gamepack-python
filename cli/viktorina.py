def run_quiz():
    """Основная функция запуска викторины"""

    # 1. Список вопросов (каждый вопрос - словарь)
    questions = [
        {
            "question": "Какой тип данных в Python является неизменяемым?",
            "options": ["A) Список (list)", "B) Словарь (dict)", "C) Кортеж (tuple)", "D) Множество (set)"],
            "answer": "C"
        },
        {
            "question": "Какой оператор используется для возведения в степень?",
            "options": ["A) ^", "B) **", "C) //", "D) %"],
            "answer": "B"
        },
        {
            "question": "Что выведет `print(type([]))`?",
            "options": ["A) <class 'dict'>", "B) <class 'list'>", "C) <class 'tuple'>", "D) <class 'set'>"],
            "answer": "B"
        }
    ]

    score = 0  # Счетчик правильных ответов

    print("🎉 Добро пожаловать в викторину по Python!")
    print("=" * 40)

    # 2. Основной игровой цикл
    for i, q in enumerate(questions, 1):
        print(f"\nВопрос {i}: {q['question']}")

        # Выводим варианты ответов
        for option in q["options"]:
            print(f"  {option}")

        # Получаем ответ пользователя
        user_answer = input("\nВаш ответ (A/B/C/D): ").strip().upper()

        # 3. Проверяем ответ
        if user_answer == q["answer"]:
            print("✅ Правильно!")
            score += 1
        else:
            print(f"❌ Неверно. Правильный ответ: {q['answer']}")

        print("-" * 30)

    # 4. Выводим итоговый результат
    print("\n" + "=" * 40)
    print(f"ВИКТОРИНА ЗАВЕРШЕНА!")
    print(f"Ваш результат: {score} из {len(questions)}")

    # Можно добавить оценку
    percentage = (score / len(questions)) * 100
    if percentage >= 80:
        print("🎉 Отличный результат!")
    elif percentage >= 60:
        print("👍 Хорошо!")
    else:
        print("📚 Есть что повторить!")

# Запускаем викторину
if __name__ == "__main__":
    run_quiz()
