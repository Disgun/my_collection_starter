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
        function showError(fieldElement, message){
            const parent = fieldElement.parentElement;
            const errorSpan = parent.querySelector('.error-message');

            if(errorSpan){
                errorSpan.textContent = message;
                errorSpan.classList.add('visible');
            }
        }

        function clearErrors() {
            document.querySelectorAll('.error-message').forEach(span => {
                span.textContent = '';
                span.classList.remove('visible');
            });
        }

        clearErrors();

        const titleInput = document.getElementById('title');
        const yearInput = document.getElementById('year');
        
        // Пример кастомной проверки
        if (titleInput.value.trim().length < 3) {
            showError(titleInput, 'Название должно содержать минимум 3 символа');
            return; // Прерываем выполнение функции
        }
        if (yearInput.value < 1950 || yearInput.value > 2027) {
            showError(yearInput, 'Год должен быть в диапазоне от 1950 до 2027');
            return;
        }
        // Если все проверки пройдены — данные готовы к отправке
        console.log('Форма валидна, данные готовы к отправке на сервер');
        form.submit();
    });
}


 