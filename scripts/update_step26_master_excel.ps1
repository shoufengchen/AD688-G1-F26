$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$path=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
Copy-Item $path (Join-Path $env:TEMP 'AD688_Master_before_Step26.xlsx') -Force
$s=Get-Content (Join-Path $repo 'outputs\step26_market_baseline_summary.json') -Raw|ConvertFrom-Json
$a=@(Import-Csv (Join-Path $repo 'outputs\step26_market_baseline_aggregates.csv'))
if($s.cohort_coverage.Primary.source_postings -ne 28 -or $s.cohort_coverage.Adjacent.source_postings -ne 63){throw 'Cohort mismatch'}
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
$rows=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $a){$rows.Add(@($x.metric,$x.label,[int]$x.count,[int]$x.denominator))}
$pay=New-Object 'System.Collections.Generic.List[object]'
foreach($item in $s.salary_stats.PSObject.Properties){
 $v=$item.Value;$pay.Add(@($item.Name,[int]$v.n,[double]$v.median,[double]$v.mean,'Advertised annual USD midpoint; not verified base/total pay'))
}
$xl=$null;$book=$null
try{
 $xl=New-Object -ComObject Excel.Application;$xl.Visible=$false;$xl.DisplayAlerts=$false
 $book=$xl.Workbooks.Open($path);$before=$book.Worksheets.Count
 Add-Tab $book 'M02 Market Baseline' @('Metric','Label','Count','Denominator') $rows.ToArray() @(30,44,15,16)
 Add-Tab $book 'M02 Salary Sensitivity' @('Analytical unit','Eligible n','Median USD','Mean USD','Interpretation') $pay.ToArray() @(36,15,18,18,55)
 $ps=$book.Worksheets.Item('M02 Salary Sensitivity');$ps.Range('C2:D5').NumberFormat='#,##0.00'
 $tr=$book.Worksheets.Item('Step Tracker');$r=0
 for($j=2;$j -le $tr.UsedRange.Rows.Count;$j++){if([string]$tr.Cells.Item($j,1).Text -eq '26'){$r=$j;break}}
 if($r -eq 0){$r=$tr.UsedRange.Rows.Count+1}
 $tr.Cells.Item($r,1).Value2='26';$tr.Cells.Item($r,2).Value2='Market Baseline; cleaned panel, dictionary and EDA'
 $tr.Cells.Item($r,3).Value2='Module executed';$tr.Cells.Item($r,4).Value2='market_baseline.qmd';$tr.Cells.Item($r,5).Value2='Group 1'
 $tr.Cells.Item($r,6).Value2='91 restricted rows; 7 aggregate figures; 28 direct / 63 adjacent; salary 16';$tr.Rows.Item($r).RowHeight=49
 if($book.Worksheets.Item('M02 Market Baseline').UsedRange.Rows.Count -ne ($a.Count+1)){throw 'Aggregate table row mismatch'}
 if($book.Worksheets.Item('M02 Salary Sensitivity').UsedRange.Rows.Count -ne 5){throw 'Salary comparison mismatch'}
 $book.Save()
 Write-Output ('MASTER VERIFIED: tabs='+$book.Worksheets.Count+' prior='+$before+' aggregate rows='+$a.Count+' salary units=4')
}finally{
 if($book){$book.Close($false)}
 if($xl){$xl.Quit();[System.Runtime.Interopservices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
