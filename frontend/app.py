import streamlit as st
import requests
st.set_page_config(page_title="Demo habit tracker", layout='wide')

st.title("Демо Habit-Tracker")

#if st.button("Посмотреть список привычек"):
    #try:
response = requests.get(
    "http://127.0.0.1:8000/habits",
    timeout=15
)

if response.ok:
    habits = response.json()
    
    st.subheader("Список привычек")
    
    for habit in habits:
        with st.expander(f"{habit['name']}"):
            st.write(f"Описание: {habit['notes']}")
            st.write(f"Приоритет: {habit['priority']}")
            st.write(f"Частота: {habit['frequency']}")
            st.write(f"Статус: {habit['completed']}")

else:
    st.error("Ошибка загрузки")

    #except Exception as e:
        #st.error(f"ERROR: {e}")

st.divider()

col_1, col_2 = st.columns(2)

with col_1:

    st.subheader("Создать привычку")

    name = st.text_input("Новая привычка", placeholder='Введите название привычки')
    notes = st.text_input("Описание", placeholder='Введите текст')
    priority_options = ['Очень важно', 'Важно', 'Средне', 'Опционально']

    select_priority = st.selectbox(
        label="Выберите приоритетность привычки",
        options=priority_options,
        label_visibility='collapsed',
        index=None,
        placeholder="Выберите приоритетность привычки"
    )

    frequency = st.text_input("Частота выполнения", placeholder='Введите текст')

    if st.button("Добавить привычку"):

        if not name:
            st.warning("Введите название привычки")

        payload = {
            "name": name,
            "notes": notes,
            "priority": select_priority,
            "frequency": frequency
        }

        try:
            response = requests.post(
                "http://127.0.0.1:8000/habits", 
                json=payload,
                timeout=15
            )

            if response.ok:
                result = response.json()
                st.success("Привычка успешно добавлена")
                st.balloons()

            else:
                st.error("Ошибка сервера")

        except Exception as e:
            st.error(f"ERROR: {e}")


with col_2:

    st.subheader("Обновить привычку")

    habit_id = st.number_input("Введите ID привычки, которую хотите обновить", min_value=1, step=1)
    name = st.text_input("Обновить название", placeholder='Введите новое название')
    notes = st.text_input("Обновить описание", placeholder='Введите текст')
    priority_options = ['Очень важно', 'Важно', 'Средне', 'Опционально']

    select_priority = st.selectbox(
        label="Обновить приоритетность привычки",
        options=priority_options,
        label_visibility='collapsed',
        index=None,
        placeholder="Обновить приоритетность привычки"
    )

    frequency = st.text_input("Обновить частоту выполнения", placeholder='Введите текст')

    completed_options = [True, False]

    completed = st.selectbox(
        label="Статус привычки",
        options=completed_options,
        label_visibility='collapsed',
        index=None,
        placeholder="Обновить статус привычки"
    )

    if st.button("Обновить привычку"):
        if not habit_id:
            st.warning("Введите ID привычки")
 
        payload = {
            "name": name,
            "notes": notes,
            "priority": select_priority,
            "frequency": frequency,
            "completed": completed
        }

        try:
            response = requests.put(
                f"http://127.0.0.1:8000/habits/{habit_id}", 
                json=payload,
                timeout=15
            )

            if response.ok:
                result = response.json()
                st.success("Привычка успешно обновлена")

            else:
                st.error("Ошибка сервера")

        except Exception as e:
            st.error(f"ERROR: {e}")

    
    st.divider()

    st.subheader("Удалить привычку")

    delete_id = st.number_input(
        "Введите ID привычки, которую хотите удалить", 
        min_value=1,
        step=1
    )

    if st.button("Удалить привычку"):

        response = requests.delete(
            f"http://127.0.0.1:8000/habits/{delete_id}",
            timeout=15
        )

        if response.ok:
            st.success("Привычка успешно удалена")

        else:
            st.error("Ошибка сервера")