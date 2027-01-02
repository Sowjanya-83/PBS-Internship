using System.Linq;

int[] marks = { 45, 80, 90, 35, 75 };

var passed = marks.Where(m => m >= 40);

foreach (int mark in passed)
{
    Console.WriteLine(mark);
}