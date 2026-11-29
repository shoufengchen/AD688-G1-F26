$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$path=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
Copy-Item $path (Join-Path $env:TEMP 'AD688_Master_before_Step35.xlsx') -Force
function Add-Tab($book,$name,$headers,$rows,$widths) {
 $old=$null;try{$old=$book.Worksheets.Item($name)}catch{}
 if($old){$old.Delete()}
 $ws=$book.Worksheets.Add();$ws.Name=$name
 for($j=0;$j -lt $headers.Count;$j++){$ws.Cells.Item(1,$j+1).Value2=[string]$headers[$j]}
 $i=2
 foreach($row in $rows){
   for($j=0;$j -lt $headers.Count;$j++){
    $v=$row[$j];if($v -is [int] -or $v -is [double]){$ws.Cells.Item($i,$j+1).Value2=[double]$v}else{$ws.Cells.Item($i,$j+1).Value2=[string]$v}
   };$i++
 }
 $range=$ws.Range($ws.Cells(1,1),$ws.Cells($i-1,$headers.Count));$range.WrapText=$true;$range.VerticalAlignment=-4160
 $h=$ws.Range($ws.Cells(1,1),$ws.Cells(1,$headers.Count));$h.Interior.Color=7031584;$h.Font.Bold=$true;$h.Font.Color=16777215;$h.RowHeight=32
 for($j=0;$j -lt $widths.Count;$j++){$ws.Columns.Item($j+1).ColumnWidth=$widths[$j]}
 $ws.Range($ws.Cells(2,1),$ws.Cells($i-1,$headers.Count)).RowHeight=30
 $null=$range.AutoFilter();$ws.Activate();$null=$ws.Range('A2').Select();$book.Application.ActiveWindow.FreezePanes=$true
}
$a=@(Import-Csv (Join-Path $repo 'outputs/step35_main_notebook_inventory.csv'))
if($a.Count -ne 6){throw 'Inventory mismatch'}
$rows=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $a){$rows.Add(@($x.notebook,$x.source_steps,[int]$x.code_cells,$x.execution_state))}
$xl=$null;$book=$null
try{
 $xl=New-Object -ComObject Excel.Application;$xl.Visible=$false;$xl.DisplayAlerts=$false
 $book=$xl.Workbooks.Open($path)
 Add-Tab $book 'Main Notebook Index' @('Notebook','Source steps','Code cells','Execution state') $rows.ToArray() @(55,80,14,36)
 $tracker=$book.Worksheets.Item('Step Tracker');$n=$tracker.UsedRange.Rows.Count+1
 $tracker.Cells.Item($n,1).Value2='35';$tracker.Cells.Item($n,2).Value2='Consolidate six main Jupyter notebooks'
 $tracker.Cells.Item($n,3).Value2='Executed; self-assessment pending';$tracker.Cells.Item($n,4).Value2='docs/STEP35_NOTEBOOK_CONSOLIDATION.md';$tracker.Cells.Item($n,5).Value2='Group 1';$tracker.Cells.Item($n,6).Value2='108 code cells; 9 exact output hashes; 48 historical notebooks archived; 3 Python helpers retained';$tracker.Rows.Item($n).RowHeight=49
 if($book.Worksheets.Item('Main Notebook Index').UsedRange.Rows.Count -ne 7){throw 'Index row mismatch'}
 $book.Save();Write-Output ('MASTER VERIFIED: tabs='+$book.Worksheets.Count)
}finally{
 if($book){$book.Close($false)}
 if($xl){$xl.Quit();[System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
