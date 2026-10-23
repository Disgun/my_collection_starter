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