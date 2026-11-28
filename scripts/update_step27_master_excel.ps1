$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$path=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
Copy-Item $path (Join-Path $env:TEMP 'AD688_Master_before_Step27.xlsx') -Force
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
$bench=@(Import-Csv (Join-Path $repo 'outputs/step27_competency_benchmark.csv'))
if($bench.Count -ne 12){throw 'Benchmark mismatch'}
$rows=New-Object 'System.Collections.Generic.List[object]'
$blank=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $bench){
 $rows.Add(@($x.competency,[int]$x.primary_count,[int]$x.primary_covered_n,[int]$x.adjacent_count,[int]$x.adjacent_covered_n,[int]$x.latest_link_count,[int]$x.latest_link_covered_n,[int]$x.excluding_roblox_strava_count,[int]$x.excluding_roblox_strava_covered_n,$x.included_source_labels))
 if($x.competency -ne 'Tableau'){$blank.Add(@('',$x.competency,'','','',[int]3))}
}
$xl=$null;$book=$null
try{
 $xl=New-Object -ComObject Excel.Application;$xl.Visible=$false;$xl.DisplayAlerts=$false
 $book=$xl.Workbooks.Open($path);$before=$book.Worksheets.Count
 Add-Tab $book 'M03 Skill Benchmark' @('Competency','Primary count','Primary covered n','Adjacent count','Adjacent covered n','Latest link count','Latest link covered n','Excluding two count','Excluding two covered n','Exact source labels') $rows.ToArray() @(36,16,17,16,17,16,17,16,18,68)
 Add-Tab $book 'M03 Blank Self Assessment' @('Member ID (private copy)','Competency','Self-rating 1-5','Evidence or course','Consent yes/no','Proposed learning target') $blank.ToArray() @(24,38,16,45,20,20)
 $ws=$book.Worksheets.Item('M03 Blank Self Assessment')
 $range=$ws.Range('C2:C12')
 $range.Validation.Delete()
 $range.Validation.Add(1,1,1,'1','5')
 $range.Validation.IgnoreBlank=$true
 $range.Validation.InputTitle='Actual self-rating'
 $range.Validation.InputMessage='1 Beginner, 2 Basic, 3 Intermediate, 4 Advanced, 5 Expert'
 $range.Validation.ErrorMessage='Enter a whole number from 1 to 5.'
 $range.Interior.Color=15921906
 $ws.Range('A14:F14').Merge();$ws.Range('A14').Value2='BLANK TEMPLATE ONLY. Fill a private copy; do not commit completed assessments.'
 $ws.Range('A14').Font.Bold=$true;$ws.Range('A14').WrapText=$true;$ws.Rows.Item(14).RowHeight=30
 $tr=$book.Worksheets.Item('Step Tracker');$r=0
 for($j=2;$j -le $tr.UsedRange.Rows.Count;$j++){if([string]$tr.Cells.Item($j,1).Text -eq '27'){$r=$j;break}}
 if($r -eq 0){$r=$tr.UsedRange.Rows.Count+1}
 $tr.Cells.Item($r,1).Value2='27';$tr.Cells.Item($r,2).Value2='Market skill demand and team self-assessment protocol'
 $tr.Cells.Item($r,3).Value2='Market analysis complete; member ratings pending';$tr.Cells.Item($r,4).Value2='skill_gap_analysis.qmd';$tr.Cells.Item($r,5).Value2='Group 1'
 $tr.Cells.Item($r,6).Value2='23/28 primary covered; 53/63 adjacent; 12 competency groups; blank assessment';$tr.Rows.Item($r).RowHeight=49
 if($book.Worksheets.Item('M03 Skill Benchmark').UsedRange.Rows.Count -ne 13){throw 'Benchmark rows mismatch'}
 if($xl.WorksheetFunction.CountA($ws.Range('C2:C12')) -ne 0){throw 'Ratings must remain blank'}
 $book.Save()
 Write-Output ('MASTER VERIFIED: tabs='+$book.Worksheets.Count+' prior='+$before+' benchmark=12 blank ratings=11')
}finally{
 if($book){$book.Close($false)}
 if($xl){$xl.Quit();[System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
