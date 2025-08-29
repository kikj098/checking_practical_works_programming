type
  TDirect = (horz, vert);
  TOrder = (direct, reverse, valley, mountain);
  TLoop = (wd, ru);

var
  f: text;

function do_task(order: TOrder; out_direct: TDirect; loop_type: TLoop; limit: integer): string;
var
  condition: integer->boolean;
  i, loop_limit: integer;
  out, line_end: string;
begin
  out := 'Введите число: ';
  
  if 
  then line_end := #10;
  
  case order of
    direct: i := 1;
    reverse: i := limit;
  else i := -limit;
  end;
  
  if order = reverse
  then 
    if loop_type = wd
    then condition := x -> x > 0
    else condition := x -> x <= 0
  else
    if loop_type = wd
    then condition := x -> x < limit+1
    else condition := x -> x > limit;
  
  if loop_type = wd
    then
    while condition(i) do
    begin
      out += inttostr(limit - abs(i)) + line_end;
      i := i + 1;
    end
  else 
    repeat
      out += inttostr(limit - abs(i)) + line_end;
      i := i + 1;  
    until condition(i);
  
  result += out;
end;

begin
  write(do_task(mountain, horz, wd, 3))
end.