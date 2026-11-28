
from flask import Blueprint, jsonify, request, session
from database import get_db_connection

ai_assistant = Blueprint("ai_assistant", __name__)


def generate_response(message):
    text = message.lower()

    if any(word in text for word in ["sad", "lonely", "upset", "low"]):
        return (
            "I'm sorry you're feeling this way. Remember that your feelings "
            "matter. Try talking to someone you trust, taking a short break, "
            "or doing something that brings you comfort."
        )

    elif any(word in text for word in ["stress", "stressed", "anxiety", "anxious"]):
        return (
            "It sounds like things feel overwhelming right now. Take a slow "
            "breath in and out. Try breaking your responsibilities into "
            "smaller steps and focus on one thing at a time."
        )

    elif any(word in text for word in ["study", "exam", "assignment"]):
        return (
            "You can do this! Try studying for 25 minutes and taking a "
            "5-minute break. Set one small, achievable goal to get started."
        )

    elif any(word in text for word in ["happy", "good", "great", "excited"]):
        return (
            "That's wonderful to hear! Keep doing the things that make "
            "you feel positive. Celebrate your little achievements."
        )

    else:
        return (
            "Thank you for sharing that with me. I'm here to listen. "
            "Would you like to tell me a little more about how you're feeling?"
        )


@ai_assistant.route("/chat", methods=["POST"])
def chat():
    if "student_id" not in session:
        return jsonify({"message": "Please log in first."}), 401

    data = request.get_json() or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"message": "Please enter a message."}), 400

    ai_response = generate_response(message)

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO ai_chat_history
            (student_id, user_message, ai_response)
            VALUES (%s, %s, %s)
        """, (session["student_id"], message, ai_response))

        connection.commit()

        return jsonify({
            "status": "success",
            "user_message": message,
            "ai_response": ai_response
        })

    except Exception as e:
        if connection:
            connection.rollback()
        return jsonify({"message": str(e)}), 500

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


@ai_assistant.route("/history", methods=["GET"])
def history():
    if "student_id" not in session:
        return jsonify({"message": "Please log in first."}), 401

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT chat_id, user_message, ai_response, created_at
            FROM ai_chat_history
            WHERE student_id = %s
            ORDER BY created_at ASC
        """, (session["student_id"],))

        chats = cursor.fetchall()

        for chat_item in chats:
            chat_item["created_at"] = chat_item["created_at"].isoformat()

        return jsonify({
            "status": "success",
            "history": chats
        })

    except Exception as e:
        return jsonify({"message": str(e)}), 500

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
