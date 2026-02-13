def transfer(from_account, to_account, amount):
    """
    transfer(): Safley transfers a specifed amount of money from one account to another

    Parameters
        from_account: the account object to withdraw from
        to_account: the account object to deposit into
        amount: the total sum of money to be transfered
    """
    primary, secondary = sorted([from_account, to_account], key=lambda x: x.account_id)

    with primary.lock:
        with secondary.lock:
            from_account.withdraw(amount)
            to_account.deposit(amount)
