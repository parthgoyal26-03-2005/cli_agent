// Basic JavaScript for Todo App

document.getElementById('add-btn').addEventListener('click', function() {
    const input = document.getElementById('new-todo');
    const text = input.value.trim();
    if (text !== '') {
        addTodoItem(text);
        input.value = '';
    }
});

function addTodoItem(text) {
    const li = document.createElement('li');
    li.textContent = text;
    const delBtn = document.createElement('button');
    delBtn.textContent = 'Delete';
    delBtn.addEventListener('click', function() {
        li.remove();
    });
    li.appendChild(delBtn);
    document.getElementById('todo-list').appendChild(li);
}

// Optional: Add Enter key support
document.getElementById('new-todo').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        document.getElementById('add-btn').click();
    }
});
