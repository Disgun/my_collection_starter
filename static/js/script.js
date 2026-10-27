// === Задание: Напиши здесь JS-код для фильтров и поиска ===

// Пример структуры:
// document.addEventListener('DOMContentLoaded', function() {
//     const searchInput = document.getElementById('search');
//     const filterSelect = document.getElementById('filter');
//     
//     searchInput.addEventListener('input', function() {
//         // Фильтрация карточек по названию
//     });
//     
//     filterSelect.addEventListener('change', function() {
//         // Фильтрация по жанру
//     });
// });

document.addEventListener('DOMContentLoaded', () => {
    const cards = document.querySelectorAll('.card');

    cards.forEach((card,index) => {
        setTimeout(()=> {
            card.classList.add('visible');
        }, index*150); //задержка для эффекта волны
    })
})

// Находим форму по ID
const form = document.getElementById('add-form');
// Проверяем, существует ли форма (чтобы не было ошибок на других страницах)
if (form) {
    // Вешаем слушатель на событие отправки
    form.addEventListener('submit', function (event) {
        // Отменяем стандартное поведение браузера (перезагрузку страницы)
        event.preventDefault();
        // Получаем значения полей
        const titleInput = document.getElementById('title');
        const yearInput = document.getElementById('year');
        // Пример кастомной проверки
        if (titleInput.value.trim().length < 3) {
            alert('Название должно содержать минимум 3 символа');
            return; // Прерываем выполнение функции
        }
        if (yearInput.value < 1800 || yearInput.value > 2099) {
            alert('Год должен быть в диапазоне от 1800 до 2099');
            return;
        }
        // Если все проверки пройдены — данные готовы к отправке
        console.log('Форма валидна, данные готовы к отправке на сервер');
        // form.submit(); // (опционально) программная отправка формы
    });
}


 