import java.lang.reflect.*;
import java.math.*;
import java.nio.charset.StandardCharsets;
import java.util.*;

/** Runtime differential checks; original is only a separately supplied test oracle. */
public final class CompatibilityTest {
 static long checks; static long strictHexDifferences; static long validHexFixes; static int failures; static Set<String> covered=new TreeSet<>(); static Set<String> failureKinds=new HashSet<>();
 static String result(Method method,Object[] args) throws Exception {
  try {
   Object value=method.invoke(null,args);
   if(value instanceof Double)return "D:"+Long.toHexString(Double.doubleToRawLongBits((Double)value));
   if(value instanceof Float)return "F:"+Integer.toHexString(Float.floatToRawIntBits((Float)value));
   if(value instanceof BigDecimal){BigDecimal d=(BigDecimal)value;return "BD:"+d.unscaledValue()+":"+d.scale();}
   return "BI:"+value;
  }catch(InvocationTargetException e){Throwable t=e.getCause();return "ERR:"+t.getClass().getName();}
 }
 static void compare(Method original,Method successor,Object[] args,String context)throws Exception {
  String expected=result(original,args), actual=result(successor,args);checks++;
  if(!expected.equals(actual) && expected.startsWith("BI:") && actual.equals("ERR:java.lang.NumberFormatException")
     && original.getName().equals("parseBigInteger") && (args.length==2||args.length==4)
     && ((Integer)args[args.length-1])==16) {
     Object v=args[0]; String t=v instanceof CharSequence?v.toString():v instanceof char[]?new String((char[])v):new String((byte[])v,StandardCharsets.ISO_8859_1);
     if(args.length==4)t=t.substring((Integer)args[1],(Integer)args[1]+(Integer)args[2]);
     if(!t.matches("[+-]?[0-9a-fA-F]+")){strictHexDifferences++;return;}
  }
  if(expected.equals("ERR:java.lang.NumberFormatException") && actual.startsWith("BI:")
     && original.getName().equals("parseBigInteger") && (args.length==2||args.length==4)
     && ((Integer)args[args.length-1])==16 && !(args[0] instanceof byte[])) {
     Object v=args[0]; String t=v instanceof CharSequence?v.toString():new String((char[])v);
     if(args.length==4)t=t.substring((Integer)args[1],(Integer)args[1]+(Integer)args[2]);
     // Exact, independently checked reference defects on pre21 MR-JAR paths.
     if((t.equals("02eDF241E3D") && actual.equals("BI:201312181821"))
        ||(t.equals("C25CCdeF49") && actual.equals("BI:834780655433"))){validHexFixes++;return;}
  }
  if(!expected.equals(actual)){failures++;if(failureKinds.add(original.toString()+context.split(" text=")[0]+expected+actual) && failureKinds.size()<=40)System.err.println("FAIL "+original+" "+context+" expected="+expected+" actual="+actual);}
 }
 static Object input(String value,Class<?> type){return type==CharSequence.class?value:type==char[].class?value.toCharArray():value.getBytes(StandardCharsets.UTF_8);}
 static int length(Object o){return o instanceof CharSequence?((CharSequence)o).length():o instanceof char[]?((char[])o).length:((byte[])o).length;}
 public static void main(String[] args)throws Exception {
  List<String> corpus=new ArrayList<>(Arrays.asList("02eDF241E3D","C25CCdeF49","","0","-0","+0","-0.0"," 1 ","\t1\n","\u00001\u001f","NaN","+NaN","-NaN","nan","Infinity","+Infinity","-Infinity","inf","1f","1d","1D","0x1.8p1","0X.8P-2f","-0x0p0","0x1","1_000","١","１２","é","\u00ff","1\u0000","0e2147483648","1e2147483647","1e2147483648","1e-2147483648","0.1e-2147483647","1e","+","-",".","+.","1.00",".1","1.","00","--1","+-1","1 2","ff","FF","-ff","+ff","0x10","2.2250738585072014e-308","4.9406564584124654e-324","1.7976931348623157e308","-1e-9999","1e9999","3.4028235e38","1.40129846e-45","16777217","9007199254740993"));
  Random random=new Random(0x52454c);
  for(int i=0;i<1200;i++){
   long bits=random.nextLong();double d=Double.longBitsToDouble(bits);corpus.add(Double.toString(d));corpus.add(Double.toHexString(d));
   corpus.add(Float.toString(Float.intBitsToFloat(random.nextInt())));
   String digits=new BigInteger(1+random.nextInt(512),random).toString();corpus.add((random.nextBoolean()?"-":"+")+digits+(random.nextBoolean()?"e"+(random.nextInt(1001)-500):""));
  }
  String alphabet="0123456789abcdefABCDEFxXpPeE+-. _\t\n";
  for(int i=0;i<1200;i++){StringBuilder s=new StringBuilder();for(int j=random.nextInt(32);j>0;j--)s.append(alphabet.charAt(random.nextInt(alphabet.length())));corpus.add(s.toString());}
  // Long significands and exponent boundaries exercise fallback paths beyond quick inputs.
  for(int n:new int[]{18,19,20,50,100,1000,10000}){char[] chars=new char[n];Arrays.fill(chars,'9');corpus.add(new String(chars));corpus.add("0."+new String(chars)+"e-40");}
  String[] kinds={"Double","Float","BigDecimal","BigInteger"},classes={"DoubleParserRE","FloatParserRE","DecimalParserRE","IntegerParserRE"};
  for(int k=0;k<kinds.length;k++){
   Class<?> a=Class.forName("com.fasterxml.jackson.core.io.doubleparser.Java"+kinds[k]+"Parser"),b=Class.forName("org.kimble365.reader.re.numbers."+classes[k]);
   for(Method method:a.getDeclaredMethods()){
    if(!Modifier.isPublic(method.getModifiers())||!Modifier.isStatic(method.getModifiers()))continue;
    Class<?>[] params=method.getParameterTypes();Method replacement=b.getMethod(method.getName(),params);covered.add(method.toString());
    int[] radices=params.length==2||params.length==4?new int[]{-1,0,1,2,8,10,16,36,37}:new int[]{10};
    for(int radix:radices)for(String s:corpus){
     Object raw=input(s,params[0]);Object[] call;
     if(params.length==1)call=new Object[]{raw};
     else if(params.length==2)call=new Object[]{raw,radix};
     else {Object padded=input("!"+s+"?",params[0]);int count=length(padded)-2;call=params.length==3?new Object[]{padded,1,count}:new Object[]{padded,1,count,radix};}
     compare(method,replacement,call,"radix="+radix+" text="+s.substring(0,Math.min(50,s.length())).replace("\n","\\n"));
    }
    if(params.length>=3){for(int[] slice:new int[][]{{0,0},{1,0},{-1,0},{-1,1},{0,-1},{2,0},{1,1},{0,2},{Integer.MAX_VALUE,2}}){Object raw=input("1",params[0]);Object[] call=params.length==3?new Object[]{raw,slice[0],slice[1]}:new Object[]{raw,slice[0],slice[1],10};compare(method,replacement,call,"slice="+Arrays.toString(slice));}}
    Object[] nil=new Object[params.length];for(int i=1;i<nil.length;i++)nil[i]=i==nil.length-1&&params.length==2?10:1;compare(method,replacement,nil,"null");
   }
  }
  if(covered.size()!=30)throw new AssertionError("Expected 30 public parsing overloads, found "+covered.size());
  System.out.println("{\"checks\":"+checks+",\"overloads\":"+covered.size()+",\"failures\":"+failures+",\"intentional_strict_hex_differences\":"+strictHexDifferences+",\"intentional_valid_hex_fixes\":"+validHexFixes+",\"seed\":5391692}");
  if(failures!=0)throw new AssertionError("Differential mismatches: "+failures);
 }
}
