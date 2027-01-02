using System.Data;

DataTable table = new DataTable();

table.Columns.Add("Id", typeof(int));
table.Columns.Add("Name", typeof(string));
table.Columns.Add("Marks", typeof(int));

table.Rows.Add(1, "Sowjanya", 85);
table.Rows.Add(2, "Ananya", 90);

foreach (DataRow row in table.Rows)
{
    Console.WriteLine(row["Name"] + " " + row["Marks"]);
}