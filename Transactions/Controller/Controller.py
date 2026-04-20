from Model.Model import Account, Transaction, get_session

def transfer_money(from_id, to_id, amount):
    session = get_session()

    try:
        sender = session.query(Account).filter_by(ID=from_id).first()
        receiver = session.query(Account).filter_by(ID=to_id).first()
        if not sender:
            return "ERR: Sender not found . . ."

        if not receiver:
            return "ERR: Receiver not found . . ."

        if sender.Balance < amount:
            return "ERR: Not enough money . . ."

        sender.Balance -= amount
        receiver.Balance += amount

        log = Transaction(
            FromAccount=from_id,
            ToAccount=to_id,
            Amount=amount
        )

        session.add(log)

        session.commit()
        return "Transfer successful :)"

    except Exception as e:
        session.rollback()
        return f"Transfer failed: {e}"

    finally:
        session.close()