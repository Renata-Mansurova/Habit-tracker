import streamlit as st
import requests
st.set_page_config(page_title="Demo habit tracker", layout='wide')

st.title("🌠 Habit-Tracker")

PRIORITY_OPTIONS = ['Очень важно', 'Важно', 'Средне', 'Опционально', '']

response = requests.get(
    "http://127.0.0.1:8000/habits",
    timeout=15
)

if response.ok:
    habits = response.json()
    completed_count = len([h for h in habits if h["completed"]])
    total = len(habits)

    col_1, col_2 = st.columns(2)

    with col_1:
        st.metric("Внедрено", completed_count)
    with col_2:
        st.metric("Всего", total)
    

    if total > 0:
        percent = int((completed_count/total) * 100)
    else:
        percent = 0

    st.subheader("📈 Прогресс")
    st.progress(percent / 100)
    st.write(f'{percent}% привычек внедрено ✔')
    if percent == 100:
        st.success("Вы молодец!")
        st.balloons()

    st.subheader("✍ Создать привычку")

    name = st.text_input("Новая привычка", placeholder='Введите название привычки')
    notes = st.text_input("Описание", placeholder='Введите текст')

    select_priority = st.selectbox(
        label="Выберите приоритетность привычки",
        options=PRIORITY_OPTIONS,
        label_visibility='collapsed',
        index=None,
        placeholder="Выберите приоритетность привычки"
    )

    frequency = st.text_input("Частота выполнения", placeholder='Введите текст')

    if st.button("Создать привычку"):

        if not name:
            st.warning("Введите название привычки")

        priority = None if select_priority == '' else select_priority

        payload = {
            "name": name,
            "notes": notes,
            "priority": priority,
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
                st.toast("Привычка успешно добавлена🎆")
                st.rerun()

            else:
                st.error("Ошибка сервера")

        except Exception as e:
            st.error(f"ERROR: {e}")

    st.divider()

    filtrat = st.selectbox("Фильтр", ["Внедрено✅", "Не внедрено❌", "Все"])
    if filtrat == "Внедрено✅":
        habits = [h for h in habits if h['completed']]
    elif filtrat == "Не внедрено❌":
        habits = [h for h in habits if not h['completed']]

    st.divider()

    for habit in habits:

        with st.container(border=True):

            st.subheader(habit["name"])
            if habit["notes"] is not None:
                st.write(habit["notes"])
            if habit["frequency"]:
                st.write(f"Частота: {habit['frequency']}")
            if habit["priority"] is not None:
                st.write(f"Приоритетность: {habit['priority']}")

        col_1, col_2, col_3 = st.columns(3)

        with col_1:

            button_text = (
                "❌ Отменить"
                if habit["completed"]
                else "✅ Внедрено"
            )

            if st.button(button_text, key=f'done_{habit["id"]}'):
                try:
                    response = requests.put(
                        f"http://127.0.0.1:8000/habits/{habit['id']}",
                        json={"completed": not habit["completed"]},
                        timeout=15
                    )

                    if response.ok:
                        result = response.json()
                        st.success("Вы успешно внедрили привычку!✅")
                        st.rerun()

                    else:
                        st.error("Ошибка сервера")

                except Exception as e:
                    st.error(f"ERROR: {e}")

        with col_2:

            with st.expander("⚙ Изменить"):
                name = st.text_input(
                    "Название", 
                    value=habit["name"],
                    key=f'name_{habit["id"]}'
                )

                notes = st.text_input(
                    "Описание",
                    placeholder="Введите текст",
                    value=habit["notes"] or "",
                    key=f'notes_{habit["id"]}'
                )
    
                priority_index = (
                    PRIORITY_OPTIONS.index(habit["priority"])
                    if habit["priority"] in PRIORITY_OPTIONS
                    else 4
                )

                select_priority = st.selectbox(
                    label="Обновить приоритетность привычки",
                    options=PRIORITY_OPTIONS,
                    label_visibility='collapsed',
                    index=priority_index,
                    placeholder="Обновить приоритетность привычки",
                    key=f'prior_{habit["id"]}'
                )

                priority = None if select_priority == '' else select_priority

                frequency = st.text_input(
                    "Частота выполнения",
                    value=habit["frequency"] or "",
                    key=f'freq_{habit["id"]}'
                )


                if st.button("Сохранить изменения", key=f'save_{habit["id"]}'):
                    payload = {
                        "name": name,
                        "notes": notes,
                        "priority": priority,
                        "frequency": frequency
                    }

                    try:
                        response = requests.put(
                            f"http://127.0.0.1:8000/habits/{habit['id']}",
                            json=payload,
                            timeout=15
                        )

                        if response.ok:
                            result = response.json()
                            st.success("Привычка успешно обновлена!")
                            st.rerun()

                        else:
                            st.error("Ошибка сервера")

                    except Exception as e:
                        st.error(f"ERROR: {e}")

        with col_3:

            if st.button("Удалить", key=f'delete_{habit["id"]}'):
                response = requests.delete(
                    f"http://127.0.0.1:8000/habits/{habit['id']}",
                    timeout=15
                )

                if response.ok:
                    st.success("Привычка успешно удалена")
                    st.rerun()

                else:
                    st.error("Ошибка сервера")