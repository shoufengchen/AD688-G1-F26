$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$path=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
Copy-Item $path (Join-Path $env:TEMP 'AD688_Master_before_Step30.xlsx') -Force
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
$a=@(Import-Csv (Join-Path $repo 'outputs/step30_career_scorecard.csv'))
$b=@(Import-Csv (Join-Path $repo 'outputs/step30_scorecard_sensitivity.csv'))
$c=@(Import-Csv (Join-Path $repo 'outputs/step30_segment_skill_benchmark.csv'))
$s=Get-Content (Join-Path $repo 'outputs/step30_scorecard_summary.json') -Raw|ConvertFrom-Json
if($a.Count -ne 27 -or $c.Count -ne 99){throw 'Scorecard count mismatch'}
function NumOrBlank($v){if([string]::IsNullOrEmpty([string]$v)){return ''};return [double]$v}
$rows=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $a){
 $rows.Add(@($x.view,$x.family,[int]$x.records,[int]$x.employer_labels,(NumOrBlank $x.largest_employer_share),[int]$x.salary_n,(NumOrBlank $x.salary_median_usd),(NumOrBlank $x.salary_coverage),[int]$x.experience_n,(NumOrBlank $x.experience_median),(NumOrBlank $x.experience_coverage),[int]$x.stated_1_to_2_years_n,(NumOrBlank $x.short_years_lower_bound),(NumOrBlank $x.short_years_upper_bound),[int]$x.advanced_title_n,[int]$x.skill_covered_n,(NumOrBlank $x.volume_score),(NumOrBlank $x.pay_score),(NumOrBlank $x.experience_proxy_score),$x.status,(NumOrBlank $x.balanced_score),(NumOrBlank $x.compensation_focus_score),(NumOrBlank $x.'early-career_focus_score'),(NumOrBlank $x.volume_focus_score)))
}
$rank=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $b){$rank.Add(@($x.view,$x.scenario,$x.family,[double]$x.score,[int]$x.rank,[int]$x.eligible_segments))}
$skill=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $c){$skill.Add(@($x.family,$x.competency,[int]$x.count,[int]$x.covered_n,[int]$x.all_n,(NumOrBlank $x.covered_share),(NumOrBlank $x.learning_weight)))}
$weights=New-Object 'System.Collections.Generic.List[object]'
foreach($p in $s.weights.PSObject.Properties){$weights.Add(@($p.Name,[double]$p.Value.volume,[double]$p.Value.pay,[double]$p.Value.experience_proxy))}
$xl=$null;$book=$null
try{
 $xl=New-Object -ComObject Excel.Application;$xl.Visible=$false;$xl.DisplayAlerts=$false
 $book=$xl.Workbooks.Open($path);$before=$book.Worksheets.Count
 Add-Tab $book 'M03 Career Scorecard' @('View','Career segment','Records','Employer labels','Largest employer share','Pay n','Median USD','Pay coverage','Experience n','Median experience','Experience coverage','1-2 yr mentions','Lower bound share','Upper bound share','Advanced title n','Skill covered n','Volume score','Pay score','Experience proxy score','Eligibility status','Balanced','Pay focus','Early career focus','Volume focus') $rows.ToArray() @(30,45,13,15,18,12,20,16,16,20,19,17,18,18,17,17,16,16,20,55,16,16,16,16)
 $ws=$book.Worksheets.Item('M03 Career Scorecard')
 foreach($col in @('E','H','K','M','N')){$ws.Range($col+'2:'+ $col+'28').NumberFormat='0.0%'}
 $ws.Range('G2:G28').NumberFormat='#,##0.00'
 $ws.Range('Q2:S28').NumberFormat='0.0';$ws.Range('U2:X28').NumberFormat='0.0'
 Add-Tab $book 'M03 Score Scenarios' @('View','Scenario','Career segment','Score','Rank','Eligible segments') $rank.ToArray() @(30,27,45,16,12,18)
 $book.Worksheets.Item('M03 Score Scenarios').Range('D2:D'+($rank.Count+1)).NumberFormat='0.0'
 Add-Tab $book 'M03 Segment Skills' @('Career segment','Competency','Count','Covered n','All n','Covered share','Learning weight') $skill.ToArray() @(45,40,14,14,14,18,18)
 $book.Worksheets.Item('M03 Segment Skills').Range('F2:G100').NumberFormat='0.0%'
 Add-Tab $book 'M03 Score Assumptions' @('Scenario','Volume','Pay','Experience proxy') $weights.ToArray() @(35,20,20,25)
 $w=$book.Worksheets.Item('M03 Score Assumptions');$w.Range('B2:D5').NumberFormat='0%'
 $w.Range('A7:B7').Value2=@('Volume max reference',21)
 $w.Range('A8:B8').Value2=@('Pay lower anchor USD',100000)
 $w.Range('A9:B9').Value2=@('Pay upper anchor USD',300000)
 $w.Range('A10:B10').Value2=@('Minimum source records',5)
 $w.Range('A11:B11').Value2=@('Minimum pay records',3)
 $w.Range('A12:B12').Value2=@('Minimum experience statements',3)
 $w.Range('A13:B13').Value2=@('Minimum covered skill lists',3)
 $w.Range('A15:D15').Merge();$w.Range('A15').Value2='Analyst-selected planning weights, not empirical hiring probabilities. No fit score without real self-assessments.';$w.Range('A15').WrapText=$true;$w.Rows.Item(15).RowHeight=36
 $tracker=$book.Worksheets.Item('Step Tracker');$r=$tracker.UsedRange.Rows.Count+1
 $tracker.Cells.Item($r,1).Value2='30';$tracker.Cells.Item($r,2).Value2='M03 preliminary career evaluation scorecard';$tracker.Cells.Item($r,3).Value2='Validated market scorecard; personal fit pending';$tracker.Cells.Item($r,4).Value2='docs/STEP30_CAREER_SCORECARD.md';$tracker.Cells.Item($r,5).Value2='Group 1';$tracker.Cells.Item($r,6).Value2='91 records; nine segments; seven scoreable; four weight scenarios; three sample views';$tracker.Rows.Item($r).RowHeight=49
 if($ws.UsedRange.Rows.Count -ne 28){throw 'Scorecard rows mismatch'}
 if($book.Worksheets.Item('M03 Segment Skills').UsedRange.Rows.Count -ne 100){throw 'Skill rows mismatch'}
 # Confirm workbook anchors were written rather than assuming Excel accepts array assignment.
 if([double]$w.Range('B7').Value2 -ne 21 -or [double]$w.Range('B9').Value2 -ne 300000){throw 'Anchor cells mismatch'}
 $book.Save();Write-Output ('MASTER VERIFIED: tabs='+$book.Worksheets.Count+' prior='+$before+' scorecard=27 segment skills=99 rankings='+$rank.Count)
}finally{
 if($book){$book.Close($false)}
 if($xl){$xl.Quit();[System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
