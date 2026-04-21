using System;
using System.Collections.Generic;

namespace BankSystem
{
    public class Transaction
    {
        public double Amount { get; }
        public string Type { get; }
        public DateTime Timestamp { get; }

        public Transaction(double amount, string type)
        {
            Amount = amount;
            Type = type;
            Timestamp = DateTime.Now;
        }

        public override string ToString()
        {
            return $"{Timestamp:yyyy-MM-dd HH:mm:ss} | {Type}: {Amount} PLN";
        }
    }

    public class Account
    {
        public string AccountNumber { get; }
        public string Owner { get; }
        private double _balance;
        public List<Transaction> History { get; }

        public Account(string accountNumber, string owner)
        {
            AccountNumber = accountNumber;
            Owner = owner;
            _balance = 0;
            History = new List<Transaction>();
        }

        public bool Deposit(double amount)
        {
            if (amount > 0)
            {
                _balance += amount;
                History.Add(new Transaction(amount, "WPŁATA"));
                return true;
            }
            return false;
        }

        public bool Withdraw(double amount)
        {
            if (amount > 0 && amount <= _balance)
            {
                _balance -= amount;
                History.Add(new Transaction(amount, "WYPŁATA"));
                return true;
            }
            return false;
        }

        public void ShowHistory()
        {
            Console.WriteLine($"\nHistoria konta {AccountNumber} ({Owner}):");
            foreach (var t in History) Console.WriteLine(t);
            Console.WriteLine($"Saldo końcowe: {_balance} PLN");
        }
    }

    class Program
    {
        static void Main(string[] args)
        {
            Account myAcc = new Account("101", "Jan Kowalski");
            Account friendAcc = new Account("202", "Anna Nowak");

            myAcc.Deposit(1500);
            if (myAcc.Withdraw(500))
            {
                friendAcc.Deposit(500);
                Console.WriteLine("Przelew zakończony sukcesem.");
            }

            myAcc.ShowHistory();
            friendAcc.ShowHistory();
        }
    }
}