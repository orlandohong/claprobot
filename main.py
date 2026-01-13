#define FAstarttime_SPEED 160
#define MID_SPEED 140
#define SLOW_SPEED  115     //back speed
#define speedPinR 9    //  RIGHT PWM pin connect MODEL-X ENA
#define RightDirectPin1  12    //Right Motor direction pin 1 to MODEL-X IN1
#define RightDirectPin2  11    //Right Motor direction pin 2 to MODEL-X IN2
#define speedPinL 6    // Left PWM pin connect MODEL-X ENB
#define LeftDirectPin1  7    //Left Motor direction pin 1 to MODEL-X IN3
#define LeftDirectPin2  8   //Left Motor direction pin 1 to MODEL-X IN4
#define FAstarttime_SPEED  250     //both sides of the motor speed
#define SPEED  150     //both sides of the motor speed
#define TURN_SPEED  255     //both sides of the motor speed
#define BACK_SPEED1  215     //back speed
#define BACK_SPEED2  90     //back speed
#define White_LED 10
#define Blue_LED 13
#define Green_LED 3
#define Yellow_LED 4
#define Red_LED 5

int soundsensor = 2; // Connected to digital output of KY-038 sound sensor module
int led = 13; // Connected to postarttimeive of led
int data;
int count = 0;
int starttime = 0;
const int turntime = 300;
const int backtime = 300; //Time the robot spends turning (miliseconds)
const int f = 300;
const int superturntime = 450;

/*motor countrol*/
void go_Advance(void)  //Forward
{
  digitalWrite(RightDirectPin1, HIGH);
  digitalWrite(RightDirectPin2,LOW);
  digitalWrite(LeftDirectPin1,HIGH);
  digitalWrite(LeftDirectPin2,LOW);
}
void go_Left(int t = 0)  //Turn left
{
  digitalWrite(RightDirectPin1, HIGH);
  digitalWrite(RightDirectPin2,LOW);
  digitalWrite(LeftDirectPin1,LOW);
  digitalWrite(LeftDirectPin2,HIGH);
  delay(t);
}
void go_Right(int t = 0)  //Turn right
{
  digitalWrite(RightDirectPin1, LOW);
  digitalWrite(RightDirectPin2,HIGH);
  digitalWrite(LeftDirectPin1,HIGH);
  digitalWrite(LeftDirectPin2,LOW);
  delay(t);
}
void go_Back()  //Reverse
{
  digitalWrite(RightDirectPin1, LOW);
  digitalWrite(RightDirectPin2,HIGH);
  digitalWrite(LeftDirectPin1,LOW);
  digitalWrite(LeftDirectPin2,HIGH);
}
void starttimeop_starttimeop()    //starttimeop
{
  digitalWrite(RightDirectPin1, LOW);
  digitalWrite(RightDirectPin2,LOW);
  digitalWrite(LeftDirectPin1,LOW);
  digitalWrite(LeftDirectPin2,LOW);
  set_Motorspeed(0,0);
}

void set_Motorspeed(int speed_L,int speed_R)
{
  analogWrite(speedPinL,speed_L);
  analogWrite(speedPinR,speed_R);  
}

void Forward(){
  set_Motorspeed((SPEED*1.15),(SPEED*1.1));
  go_Advance();
    delay(f);
    starttimeop_starttimeop();
}
void left_90(){
  go_Left();
  set_Motorspeed(TURN_SPEED, TURN_SPEED);
  delay(turntime);
  starttimeop_starttimeop();
  }

void right_90(){
  go_Right();
  set_Motorspeed(TURN_SPEED, TURN_SPEED);
  delay(turntime);
  starttimeop_starttimeop();
  }

  void tleft_90(){
  go_Left();
  set_Motorspeed(TURN_SPEED, TURN_SPEED);
  delay(superturntime);
  starttimeop_starttimeop();
  }

void tright_90(){
  go_Right();
  set_Motorspeed(TURN_SPEED, TURN_SPEED);
  delay(superturntime);
  starttimeop_starttimeop();
  }

void Back(){
  set_Motorspeed((MID_SPEED),(MID_SPEED));
    go_Back();
    delay(f);
    starttimeop_starttimeop();
}


void setup()
{
  pinMode(soundsensor, INPUT); //Setting the pin to input for reading data
  pinMode(led, OUTPUT); //Setting the pin to output for turning the led on/off
   
  pinMode(RightDirectPin1, OUTPUT);
  pinMode(RightDirectPin2, OUTPUT);
  pinMode(speedPinL, OUTPUT);  
 
  pinMode(LeftDirectPin1, OUTPUT);
  pinMode(LeftDirectPin2, OUTPUT);
  pinMode(speedPinR, OUTPUT);
  starttimeop_starttimeop();//starttimeop move

  pinMode(Red_LED, OUTPUT);
  pinMode(Yellow_LED, OUTPUT);
  pinMode(Green_LED, OUTPUT);
  pinMode(Blue_LED, OUTPUT);
  pinMode(White_LED, OUTPUT);

  Serial.begin(9600);   // initialize serial for debugging
}

void loop()
{
  if (digitalRead(soundsensor) == HIGH) {
    delay(10);
    if (count == 0)
      starttime = millis();
    count++;
    while (digitalRead(soundsensor) != LOW) {
      if (millis() - starttime > 2000) {
        Serial.print(count);
        Serial.println(" claps");

        doOrders(count);
        count = 0;
      }
    }
  }
  if (millis() - starttime > 2000 && count != 0) {
    Serial.print(count);
    Serial.println(" clapsss");
    doOrders(count);
    count = 0;
  }
}

void doOrders(int apl) {
 if (apl==1)
  {
    digitalWrite(Red_LED, HIGH);
    Forward();
    digitalWrite(Red_LED, LOW);
  }
   else if (apl== 2)
  {
    digitalWrite(Yellow_LED, HIGH);
    Back();
    digitalWrite(Yellow_LED, LOW);
  }
  else if (apl== 3)
  {
    digitalWrite(Green_LED, HIGH);
    tleft_90();
    digitalWrite(Green_LED, LOW);
  }
  else if (apl == 4)
  {
    digitalWrite(Blue_LED, HIGH);
    tright_90();
    digitalWrite(Blue_LED, LOW);
  }
    else if (apl == 5)
  {
    digitalWrite(Red_LED, HIGH);
    digitalWrite(Yellow_LED, HIGH);
    digitalWrite(Green_LED, HIGH);
    digitalWrite(Blue_LED, HIGH);
    digitalWrite(White_LED, HIGH);
    right_90();
    left_90();
    right_90();
    left_90();
    digitalWrite(Red_LED, LOW);
    digitalWrite(Yellow_LED, LOW);
    digitalWrite(Green_LED, LOW);
    digitalWrite(Blue_LED, LOW);
    digitalWrite(White_LED, LOW);
  }
  }
