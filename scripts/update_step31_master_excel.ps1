$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$path=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
Copy-Item $path (Join-Path $env:TEMP 'AD688_Master_before_Step31.xlsx') -Force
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
$a=@(Import-Csv (Join-Path $repo 'outputs/step31_mcda_scorecard.csv'))
$b=@(Import-Csv (Join-Path $repo 'outputs/step31_mcda_sensitivity.csv'))
$c=@(Import-Csv (Join-Path $repo 'outputs/step31_skill_similarity.csv'))
$s=Get-Content (Join-Path $repo 'outputs/step31_mcda_summary.json') -Raw|ConvertFrom-Json
if($a.Count -ne 27 -or $c.Count -ne 162){throw 'MCDA dimensions mismatch'}
function Num($v){if([string]::IsNullOrEmpty([string]$v)){return ''};return [double]$v}
$rows=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $a){$rows.Add(@($x.view,$x.family,[int]$x.records,(Num $x.accessibility),(Num $x.opportunity),(Num $x.diversity),(Num $x.transferability),(Num $x.compensation),(Num $x.flexibility),$x.status,(Num $x.default_score),(Num $x.default_lower_proxy),(Num $x.default_upper_proxy)))}
$coverage=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $a){$coverage.Add(@($x.view,$x.family,[int]$x.records,[int]$x.experience_n,[int]$x.short_nonadvanced_n,[int]$x.unknown_nonadvanced_n,[int]$x.canonical_links,[int]$x.employer_labels,(Num $x.hhi),[int]$x.skill_covered_n,[int]$x.transfer_comparators,[int]$x.salary_n,(Num $x.salary_median_usd),[int]$x.short_candidate_salary_n,[int]$x.mode_n,[int]$x.remote_hybrid_n,[int]$x.advanced_title_n))}
$rank=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $b){$rank.Add(@($x.view,$x.scenario,$x.family,[double]$x.score,[int]$x.rank,[int]$x.eligible_segments))}
$sim=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $c){$sim.Add(@([int]$x.min_mentions,$x.from_family,$x.to_family,(Num $x.cosine)))}
$weights=New-Object 'System.Collections.Generic.List[object]'
foreach($p in $s.weights.PSObject.Properties){$weights.Add(@($p.Name,[double]$p.Value.accessibility,[double]$p.Value.opportunity,[double]$p.Value.diversity,[double]$p.Value.transferability,[double]$p.Value.compensation,[double]$p.Value.flexibility))}
$xl=$null;$book=$null
try{
 $xl=New-Object -ComObject Excel.Application;$xl.Visible=$false;$xl.DisplayAlerts=$false
 $book=$xl.Workbooks.Open($path);$before=$book.Worksheets.Count
 Add-Tab $book 'M03 MCDA 50-30-20' @('View','Segment','Postings','Accessibility','Opportunity','Diversity','Transferability','Compensation','Flexibility','Evidence status','Default score','Unknown lower','Unknown upper') $rows.ToArray() @(29,45,13,17,17,17,17,17,17,65,17,17,17)
 Add-Tab $book 'M03 MCDA Coverage' @('View','Segment','Postings','Experience n','Short candidate n','Unknown nonadvanced n','Links','Employers','HHI','Skill n','Comparators','Pay n','Median USD','Short pay n','Mode n','Remote hybrid n','Advanced title n') $coverage.ToArray() @(29,45,13,17,18,22,13,13,13,14,15,14,19,16,14,17,18)
 Add-Tab $book 'M03 MCDA Sensitivity' @('View','Scenario','Segment','Score','Rank','Eligible segments') $rank.ToArray() @(29,37,45,15,13,18)
 Add-Tab $book 'M03 Skill Similarity' @('Min mentions','From segment','To segment','Cosine similarity') $sim.ToArray() @(18,45,45,20)
 Add-Tab $book 'M03 MCDA Weights' @('Scenario','Accessibility','Opportunity','Diversity','Transferability','Compensation','Flexibility') $weights.ToArray() @(42,18,18,18,18,18,18)
 $w=$book.Worksheets.Item('M03 MCDA Weights');$w.Range('B2:G7').NumberFormat='0%'
 $w.Range('A9:B9').Value2=@('Reference maximum canonical links',18)
 $w.Range('A10:B10').Value2=@('Pay lower anchor USD',100000)
 $w.Range('A11:B11').Value2=@('Pay upper anchor USD',300000)
 $w.Range('A12:B12').Value2=@('Minimum postings',5)
 $w.Range('A13:B13').Value2=@('Minimum known years/pay/mode/skill',3)
 $ws=$book.Worksheets.Item('M03 MCDA 50-30-20')
 $ws.Range('D2:I28').NumberFormat='0.0';$ws.Range('K2:M28').NumberFormat='0.0'
 # Keep the current default score formula-linked to the weights tab; evidence gates remain fixed.
 for($i=2;$i -le 28;$i++){
  if([string]$ws.Cells.Item($i,10).Value2 -eq 'eligible'){
    $ws.Cells.Item($i,11).Formula=('=SUMPRODUCT(D'+$i+':I'+$i+",'M03 MCDA Weights'!"+'$B$2:$G$2'+')')
  }
 }
 $xl.CalculateFull()
 for($i=0;$i -lt $a.Count;$i++){
  if($a[$i].status -eq 'eligible' -and [math]::Abs([double]$ws.Cells.Item($i+2,11).Value2-[double]$a[$i].default_score) -gt 0.00001){throw 'Formula score mismatch'}
 }
 $book.Worksheets.Item('M03 MCDA Coverage').Range('M2:M28').NumberFormat='#,##0.00'
 $book.Worksheets.Item('M03 Skill Similarity').Range('D2:D163').NumberFormat='0.000'
 $tracker=$book.Worksheets.Item('Step Tracker');$r=$tracker.UsedRange.Rows.Count+1
 $tracker.Cells.Item($r,1).Value2='31';$tracker.Cells.Item($r,2).Value2='Graduate-first six-criterion MCDA'
 $tracker.Cells.Item($r,3).Value2='Validated 50/30/20 model';$tracker.Cells.Item($r,4).Value2='docs/STEP31_GRADUATE_MCDA.md';$tracker.Cells.Item($r,5).Value2='Group 1';$tracker.Cells.Item($r,6).Value2='91/77/48 views; six evidence-based criteria; fixed gates; transferability proxy; interactive preferences';$tracker.Rows.Item($r).RowHeight=49
 if($ws.UsedRange.Rows.Count -ne 28 -or $book.Worksheets.Item('M03 Skill Similarity').UsedRange.Rows.Count -ne 163){throw 'Workbook row mismatch'}
 $book.Save();Write-Output ('MASTER VERIFIED: tabs='+$book.Worksheets.Count+' prior='+$before+' scorecard=27 similarity=162 sensitivity='+$rank.Count)
}finally{
 if($book){$book.Close($false)}
 if($xl){$xl.Quit();[System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
