$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$path=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
Copy-Item $path (Join-Path $env:TEMP 'AD688_Master_before_Step28.xlsx') -Force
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
$s=Get-Content (Join-Path $repo 'outputs/step28_expanded_summary.json') -Raw|ConvertFrom-Json
$b=@(Import-Csv (Join-Path $repo 'outputs/step28_expanded_competency_benchmark.csv'))
$a=@(Import-Csv (Join-Path $repo 'outputs/step28_expanded_aggregates.csv'))
if($s.coverage.Combined.n -ne 91 -or $s.coverage.Combined.salary_reconciled -ne 57 -or $b.Count -ne 12){throw 'Expanded scope mismatch'}
$cov=New-Object 'System.Collections.Generic.List[object]'
foreach($prop in $s.coverage.Combined.PSObject.Properties){
 $k=$prop.Name;$cov.Add(@($k,[int]$prop.Value,[int]$s.coverage.Direct.$k,[int]$s.coverage.Adjacent.$k,[int]$s.coverage.'Latest link'.$k))
}
$pay=New-Object 'System.Collections.Generic.List[object]'
foreach($prop in $s.salary_stats.PSObject.Properties){$v=$prop.Value;$pay.Add(@($prop.Name,[int]$v.n,[double]$v.median,[double]$v.mean))}
$v=$s.salary_excluding_roblox_strava;$pay.Add(@('Combined excluding Roblox and Strava',[int]$v.n,[double]$v.median,[double]$v.mean))
$skills=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $b){$skills.Add(@($x.competency,[int]$x.combined_count,[int]$x.combined_covered_n,[int]$x.direct_count,[int]$x.adjacent_count,[int]$x.latest_link_count,$x.included_source_labels))}
$agg=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $a){$agg.Add(@($x.metric,$x.label,[int]$x.count,[int]$x.denominator))}
$xl=$null;$book=$null
try{
 $xl=New-Object -ComObject Excel.Application;$xl.Visible=$false;$xl.DisplayAlerts=$false
 $book=$xl.Workbooks.Open($path);$before=$book.Worksheets.Count
 Add-Tab $book 'M03 Expanded Coverage' @('Metric','Combined','Direct','Adjacent','Latest link') $cov.ToArray() @(36,18,18,18,18)
 Add-Tab $book 'M03 Expanded Pay' @('Unit','Eligible n','Median USD','Mean USD') $pay.ToArray() @(45,18,20,20)
 $book.Worksheets.Item('M03 Expanded Pay').Range('C2:D6').NumberFormat='#,##0.00'
 Add-Tab $book 'M03 Expanded Skills' @('Competency','Combined count','Combined covered n','Direct count','Adjacent count','Latest-link count','Exact source labels') $skills.ToArray() @(40,18,20,18,18,18,70)
 Add-Tab $book 'M03 Expanded EDA' @('Metric','Label','Count','Denominator') $agg.ToArray() @(30,55,16,16)
 $tr=$book.Worksheets.Item('Step Tracker');$r=0
 for($j=2;$j -le $tr.UsedRange.Rows.Count;$j++){if([string]$tr.Cells.Item($j,1).Text -eq '28'){$r=$j;break}}
 if($r -eq 0){$r=$tr.UsedRange.Rows.Count+1}
 $tr.Cells.Item($r,1).Value2='28';$tr.Cells.Item($r,2).Value2='Expanded career scope; combined EDA and skill benchmark'
 $tr.Cells.Item($r,3).Value2='Combined analysis complete';$tr.Cells.Item($r,4).Value2='docs/STEP28_EXPANDED_SCOPE.md';$tr.Cells.Item($r,5).Value2='Group 1'
 $tr.Cells.Item($r,6).Value2='91 postings, 57 salary, 76 skills; retain direct/adjacent strata; 77 link sensitivity';$tr.Rows.Item($r).RowHeight=49
 if($book.Worksheets.Item('M03 Expanded Skills').UsedRange.Rows.Count -ne 13){throw 'Skill rows mismatch'}
 if($book.Worksheets.Item('M03 Expanded EDA').UsedRange.Rows.Count -ne ($a.Count+1)){throw 'EDA rows mismatch'}
 $book.Save()
 Write-Output ('MASTER VERIFIED: tabs='+$book.Worksheets.Count+' prior='+$before+' expanded EDA='+$a.Count)
}finally{
 if($book){$book.Close($false)}
 if($xl){$xl.Quit();[System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
