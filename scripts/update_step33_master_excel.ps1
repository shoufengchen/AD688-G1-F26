$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$path=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
Copy-Item $path (Join-Path $env:TEMP 'AD688_Master_before_Step33.xlsx') -Force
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
$a=@(Import-Csv (Join-Path $repo 'outputs/step33_score_contributions.csv'))
$b=@(Import-Csv (Join-Path $repo 'outputs/step33_rank_robustness.csv'))
$c=@(Import-Csv (Join-Path $repo 'outputs/step33_missingness_comparison.csv'))
if($a.Count -ne 9 -or $b.Count -ne 21 -or $c.Count -ne 6){throw 'Evidence count mismatch'}
function Num($v){if([string]::IsNullOrEmpty([string]$v)){return ''};return [double]$v}
$xrows=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $a){$xrows.Add(@($x.family,[int]$x.records,$x.status,(Num $x.accessibility_weighted_points),(Num $x.opportunity_weighted_points),(Num $x.diversity_weighted_points),(Num $x.transferability_weighted_points),(Num $x.compensation_weighted_points),(Num $x.flexibility_weighted_points),(Num $x.employment_points),(Num $x.development_points),(Num $x.benefit_points),(Num $x.default_score)))}
$yrows=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $b){$yrows.Add(@($x.view,$x.scenario,[int]$x.scoreable,[int]$x.common_with_default,[int]$x.comparable_pairs,[int]$x.concordant_pairs,(Num $x.pair_order_agreement),$x.top_segment,$x.top_comparison_meaningful))}
$zrows=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $c){$zrows.Add(@($x.reference_family,$x.comparison_family,[double]$x.reference_lower,[double]$x.comparison_upper,[double]$x.lower_minus_upper,$x.reference_lower_exceeds_comparison_upper))}
$xl=$null;$book=$null
try{
 $xl=New-Object -ComObject Excel.Application;$xl.Visible=$false;$xl.DisplayAlerts=$false
 $book=$xl.Workbooks.Open($path);$before=$book.Worksheets.Count
 Add-Tab $book 'M05 Score Contributions' @('Career segment','Records','Status','A points','O points','D points','T points','S points','F points','Employment /50','Development /30','Benefits /20','Composite /100') $xrows.ToArray() @(45,13,55,14,14,14,14,14,14,19,19,19,19)
 $book.Worksheets.Item('M05 Score Contributions').Range('D2:M10').NumberFormat='0.0'
 Add-Tab $book 'M05 Rank Agreement' @('View','Scenario','Scoreable','Common n','Pairs','Agree pairs','Pair agreement','Top segment','Meaningful top comparison') $yrows.ToArray() @(30,40,14,14,14,16,17,45,22)
 $book.Worksheets.Item('M05 Rank Agreement').Range('G2:G22').NumberFormat='0.0%'
 Add-Tab $book 'M05 Missingness Bounds' @('Reference segment','Comparison segment','Reference lower','Comparison upper','Difference','Lower exceeds upper') $zrows.ToArray() @(45,45,18,18,18,22)
 $book.Worksheets.Item('M05 Missingness Bounds').Range('C2:E7').NumberFormat='0.0'
 $tracker=$book.Worksheets.Item('Step Tracker');$r=$tracker.UsedRange.Rows.Count+1
 $tracker.Cells.Item($r,1).Value2='33';$tracker.Cells.Item($r,2).Value2='M05 Option C final market analysis and report draft'
 $tracker.Cells.Item($r,3).Value2='Market analytics validated; report draft';$tracker.Cells.Item($r,4).Value2='docs/STEP33_M05_FINAL_ANALYTICS.md';$tracker.Cells.Item($r,5).Value2='Group 1';$tracker.Cells.Item($r,6).Value2='9 contributions; 21 scenario/view checks; 6 bounds comparisons; 12-page report draft; actual ratings and contributions pending';$tracker.Rows.Item($r).RowHeight=49
 if($book.Worksheets.Item('M05 Score Contributions').UsedRange.Rows.Count -ne 10 -or $book.Worksheets.Item('M05 Rank Agreement').UsedRange.Rows.Count -ne 22 -or $book.Worksheets.Item('M05 Missingness Bounds').UsedRange.Rows.Count -ne 7){throw 'Workbook row mismatch'}
 $book.Save();Write-Output ('MASTER VERIFIED: tabs='+$book.Worksheets.Count+' prior='+$before+' scores=9 agreement=21 bounds=6')
}finally{
 if($book){$book.Close($false)}
 if($xl){$xl.Quit();[System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
