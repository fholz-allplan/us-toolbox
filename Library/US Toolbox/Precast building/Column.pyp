<?xml version="1.0" encoding="utf-8"?>
<Element>
  <Script>
    <Name>AllbauParts\PrecastColumn.py</Name>
    <Title>Column</Title>
    <TextId>1000</TextId>
    <Version>1.0.13.2</Version>
    <ReadLastInput>True</ReadLastInput>
  </Script>

  #include PrecastColumnCorbelReinfSubElement.incpyp;1-10
  <SubElement>
    <PyP>PrecastColumnHead.pypsub</PyP>
    <PageIndex>1</PageIndex>
    <ID>PrecastColumnHead</ID>
    <Visible>False</Visible>
  </SubElement>
  <!--Main Page-->
  <Page>
    <Name>Page1</Name>
    <Text>Main page</Text>
    <TextId>1001</TextId>

		<Parameter>
			<Name>Expander85</Name>
			<Text>Support</Text>
			<TextId>1002</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>Row1</Name>
				<Text>First time user?</Text>
				<TextId>1003</TextId>
				<ValueType>Row</ValueType>
				<Parameter>
					<Name>Button1</Name>
					<Text>Tutorial video</Text>
					<TextId>1004</TextId>
					<EventId>1000</EventId>
					<ValueType>Button</ValueType>
				</Parameter>
				<Visible>True</Visible>
			</Parameter>

			<Parameter>
				<Name>Row2</Name>
				<Text>Got some ideas?</Text>
				<TextId>1005</TextId>
				<ValueType>Row</ValueType>
				<Parameter>
					<Name>Button2</Name>
					<Text>Suggestion box</Text>
					<TextId>1006</TextId>
					<EventId>2000</EventId>
					<ValueType>Button</ValueType>
				</Parameter>
			</Parameter>
		</Parameter>

		<Parameter>
			<Name>Separator85</Name>
			<ValueType>Separator</ValueType>
		</Parameter>


    <Parameter>
      <Name>isPP</Name>
      <Text>Create PythonPart</Text>
      <TextId>1007</TextId>
      <Value>True</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
    <Parameter>
      <Name>IncludeReinf</Name>
      <Text>Include reinforcements</Text>
      <TextId>1008</TextId>
      <Value>False</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
    <Parameter>
      <Name>IncludeHead</Name>
      <Text>Create column head</Text>
      <TextId>1009</TextId>
      <Value>False</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
    
    <Parameter>
      <Name>GeometryExpander</Name>
      <Text>Geometry</Text>
      <TextId>1010</TextId>
      <Value>False</Value>
      <ValueType>Expander</ValueType>

      <Parameter>
        <Name>ColumnLength</Name>
        <Text>Column length</Text>
        <TextId>1011</TextId>
        <Value>381</Value>
        <MinValue>0</MinValue>
        <ValueType>Length</ValueType>
      </Parameter>
      <Parameter>
        <Name>ColumnWidth</Name>
        <Text>Column width</Text>
        <TextId>1012</TextId>
        <Value>381</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>ColumnLeftSlope</Name>
        <Text>Column left slope length</Text>
        <TextId>1013</TextId>
        <Value>0</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
        <MaxValue>ColumnWidth - ColumnRightSlope</MaxValue>
      </Parameter>
      <Parameter>
        <Name>ColumnRightSlope</Name>
        <Text>Column right slope length</Text>
        <TextId>1014</TextId>
        <Value>0</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
        <MaxValue>ColumnWidth - ColumnLeftSlope</MaxValue>
      </Parameter>
      <Parameter>
        <Name>ColumnHeight</Name>
        <Text>Column height</Text>
        <TextId>1015</TextId>
        <Value>2540</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
    </Parameter>
  </Page>
  <!--Corberls-->
  <Page>
    <Name>Page2</Name>
    <Text>Corbels</Text>
    <TextId>1016</TextId>

    <Parameter>
      <Name>CorbelsCount</Name>
      <Text>Number of corbels</Text>
      <TextId>1017</TextId>
      <Value>0</Value>
      <MinValue>0</MinValue>
      <MaxValue>10</MaxValue>
      <ValueType>Integer</ValueType>
    </Parameter>
    <Parameter>
      <Name>UseForAllDifferentCorbelSettings</Name>
      <Text>Use different corbel settings</Text>
      <TextId>1018</TextId>
      <Value>False</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
    <Parameter>
      <Name>UseForAllDifferentCorbelReinfSettings</Name>
      <Text>Use different corbel reinf settings</Text>
      <TextId>1019</TextId>
      <Value>False</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
    <Parameter>
      <Name>TextRow</Name>
      <Text> </Text>
      <TextId>1020</TextId>
      <ValueType>Row</ValueType>
      <Visible>UseForAllDifferentCorbelSettings == False</Visible>
      <Parameter>
        <Name>WidthText</Name>
        <Value>Width</Value>
        <ValueType>Text</ValueType>
      </Parameter>
      <Parameter>
        <Name>HeightText</Name>
        <Value>Height</Value>
        <ValueType>Text</ValueType>
      </Parameter>
      <Parameter>
        <Name>HaunchHeightText</Name>
        <Value>Haunch height</Value>
        <ValueType>Text</ValueType>
      </Parameter>
      <Parameter>
        <Name>LeftClippingText</Name>
        <Value>Left clipping</Value>
        <ValueType>Text</ValueType>
      </Parameter>
      <Parameter>
        <Name>RightClippingText</Name>
        <Value>Right clipping</Value>
        <ValueType>Text</ValueType>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>RowCorbelAllLevels</Name>
      <Text>All corbels</Text>
      <TextId>1021</TextId>
      <ValueType>Row</ValueType>
      <Visible>UseForAllDifferentCorbelSettings == False</Visible>
      <Parameter>
        <Name>CorbelWidthAllLevels</Name>
        <Value>203.2</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>CorbelHeightAllLevels</Name>
        <Value>203.2</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>HaunchHeightAllLevels</Name>
        <Value>101.6</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>LeftClippingAllLevels</Name>
        <Value>0.0</Value>
        <ValueType>Length</ValueType>
        <!--<MinValue>0</MinValue>-->
      </Parameter>
      <Parameter>
        <Name>RightClippingAllLevels</Name>
        <Value>0.0</Value>
        <ValueType>Length</ValueType>
        <!--<MinValue>0</MinValue>-->
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>CorbelConnectText</Name>
      <Text> </Text>
      <TextId>1020</TextId>
      <Value>Connect corbels by 45 deg. at corners:</Value>
      <ValueType>Text</ValueType>
      <Visible>UseForAllDifferentCorbelSettings == False</Visible>
    </Parameter>
    <Parameter>
      <Name>CorbelLeftBottomConnectAllLevels</Name>
      <Text>Left-Bottom</Text>
      <TextId>1022</TextId>
      <Value>False</Value>
      <ValueType>CheckBox</ValueType>
      <Visible>UseForAllDifferentCorbelSettings == False</Visible>
    </Parameter>
    <Parameter>
      <Name>CorbelRightBottomConnectAllLevels</Name>
      <Text>Right-Bottom</Text>
      <TextId>1023</TextId>
      <Value>False</Value>
      <ValueType>CheckBox</ValueType>
      <Visible>UseForAllDifferentCorbelSettings == False</Visible>
    </Parameter>
    <Parameter>
      <Name>CorbelRightTopConnectAllLevels</Name>
      <Text>Right-Top</Text>
      <TextId>1024</TextId>
      <Value>False</Value>
      <ValueType>CheckBox</ValueType>
      <Visible>UseForAllDifferentCorbelSettings == False</Visible>
    </Parameter>
    <Parameter>
      <Name>CorbelLeftTopConnectAllLevels</Name>
      <Text>Left-Top</Text>
      <TextId>1025</TextId>
      <Value>False</Value>
      <ValueType>CheckBox</ValueType>
      <Visible>UseForAllDifferentCorbelSettings == False</Visible>
    </Parameter>
    #include PrecastColumnCorbel.incpyp;1-10
  </Page>
  <!--Style-->
  <Page>
    <Name>Page4</Name>
    <Text>Style</Text>
    <TextId>1026</TextId>

    <Parameter>
      <Name>Layer</Name>
      <Text>Layer</Text>
      <TextId>1027</TextId>
      <Value>-1</Value>
      <ValueType>Layer</ValueType>
    </Parameter>
    <Parameter>
      <Name>Pen</Name>
      <Text>Pen</Text>
      <TextId>1028</TextId>
      <Value>-1</Value>
      <ValueType>Pen</ValueType>
    </Parameter>
    <Parameter>
      <Name>PenByLayer</Name>
      <Text>Pen by layer</Text>
      <TextId>1029</TextId>
      <Value>True</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
    <Parameter>
      <Name>Stroke</Name>
      <Text>Linetype</Text>
      <TextId>1030</TextId>
      <Value>-1</Value>
      <ValueType>Stroke</ValueType>
    </Parameter>
    <Parameter>
      <Name>StrokeByLayer</Name>
      <Text>Linetype by layer</Text>
      <TextId>1031</TextId>
      <Value>False</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
    <Parameter>
      <Name>Color</Name>
      <Text>Color</Text>
      <TextId>1032</TextId>
      <Value>-1</Value>
      <ValueType>Color</ValueType>
    </Parameter>
    <Parameter>
      <Name>ColorByLayer</Name>
      <Text>Color by layer</Text>
      <TextId>1033</TextId>
      <Value>True</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
    <Parameter>
      <Name>UseGlobalProperties</Name>
      <Text>Use global settings for pen, linetype, color</Text>
      <TextId>1034</TextId>
      <Value>False</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
  </Page>
  <!--Reinforcement-->
  <Page>
    <Name>Page3</Name>
    <Text>Reinforcement</Text>
    <TextId>1035</TextId>
    <Parameter>
      <Name>ReinfGeneralExpander</Name>
      <Text>General values</Text>
      <TextId>1036</TextId>
      <Value>True</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>ReinfConcreteGrade</Name>
        <Text>Concrete grade</Text>
        <TextId>1037</TextId>
        <Value>-1</Value>
        <ValueType>ReinfConcreteGrade</ValueType>
      </Parameter>
      <Parameter>
        <Name>ReinfSteelGrade</Name>
        <Text>Steel grade</Text>
        <TextId>1038</TextId>
        <Value>-1</Value>
        <ValueType>ReinfSteelGrade</ValueType>
      </Parameter>
      <Parameter>
        <Name>ReinfBendingRoller</Name>
        <Text>Bending roller</Text>
        <TextId>1039</TextId>
        <Value>-1</Value>
        <ValueType>ReinfBendingRoller</ValueType>
        <Visible>False</Visible>
      </Parameter>
    </Parameter>

    
    
    <Parameter>
      <Name>StirrupExpander</Name>
      <Text>Stirrups</Text>
      <TextId>1040</TextId>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>StirrupDiameter</Name>
        <Text>Bar diameter</Text>
        <TextId>1041</TextId>
        <Value>-1</Value>
        <ValueType>ReinfBarDiameter</ValueType>
        <Visible>False</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupSpacing</Name>
        <Text>Main spacing</Text>
        <TextId>1042</TextId>
        <Value>101.6</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
        <Visible>False</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupHookStartLength</Name>
        <Text>Hook start - length</Text>
        <TextId>1043</TextId>
        <Value>127</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>StirrupHookStartAngle</Name>
        <Text>Hook start - angle</Text>
        <TextId>1044</TextId>
        <Value>0</Value>
        <ValueType>Angle</ValueType>
      </Parameter>
      <Parameter>
        <Name>StirrupHookEndLength</Name>
        <Text>Hook end - length</Text>
        <TextId>1045</TextId>
        <Value>127</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>StirrupHookEndAngle</Name>
        <Text>Hook end - angle</Text>
        <TextId>1046</TextId>
        <Value>0</Value>
        <ValueType>Angle</ValueType>
      </Parameter>
      <Parameter>
        <Name>AutoStirrupShape</Name>
        <Text>Auto generate additional shapes</Text>
        <TextId>1047</TextId>
        <Value>False</Value>
        <ValueType>CheckBox</ValueType>
      </Parameter>
      <Parameter>
        <Name>DiamondShapeStirrup</Name>
        <Text>Diamond shape stirrups</Text>
        <TextId>1048</TextId>
        <Value>False</Value>
        <ValueType>CheckBox</ValueType>
        <Visible>AutoStirrupShape</Visible>
      </Parameter>

      <Parameter>
        <Name>Separator1</Name>
        <ValueType>Separator</ValueType>
      </Parameter>
      <Parameter>
        <Name>StirrupWShape</Name>
        <Text> </Text>
        <TextId>1020</TextId>
        <Value>Settings for shape along width</Value>
        <ValueType>Text</ValueType>
        <Visible>AutoStirrupShape and WidthRebarCount > 0 and not DiamondShapeStirrup</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupWBendingRoller</Name>
        <Text>Bending roller</Text>
        <TextId>1039</TextId>
        <Value>-1</Value>
        <ValueType>ReinfBendingRoller</ValueType>
        <Visible>AutoStirrupShape and WidthRebarCount > 0 and not DiamondShapeStirrup and WidthRebarCount % 2 == 0</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupWHookStartLength</Name>
        <Text>Hook start - length</Text>
        <TextId>1043</TextId>
        <Value>127</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
        <Visible>AutoStirrupShape and WidthRebarCount > 0 and not DiamondShapeStirrup</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupWHookStartAngleOpen</Name>
        <Text>Hook start - angle</Text>
        <TextId>1044</TextId>
        <Value>90</Value>
        <ValueType>Angle</ValueType>
        <Visible>AutoStirrupShape and WidthRebarCount > 0 and not DiamondShapeStirrup and (WidthRebarCount % 2 == 1)</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupWHookStartAngleClosed</Name>
        <Text>Hook start - angle</Text>
        <TextId>1044</TextId>
        <Value>90</Value>
        <ValueType>Angle</ValueType>
        <MinValue>0</MinValue>
        <MaxValue>179</MaxValue>
        <Visible>AutoStirrupShape and WidthRebarCount > 0 and not DiamondShapeStirrup and (WidthRebarCount % 2 == 0)</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupWHookEndLength</Name>
        <Text>Hook end - length</Text>
        <TextId>1045</TextId>
        <Value>127</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
        <Visible>AutoStirrupShape and WidthRebarCount > 0 and not DiamondShapeStirrup</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupWHookEndAngleOpen</Name>
        <Text>Hook end - angle</Text>
        <TextId>1046</TextId>
        <Value>90</Value>
        <ValueType>Angle</ValueType>
        <Visible>AutoStirrupShape and WidthRebarCount > 0 and not DiamondShapeStirrup and (WidthRebarCount % 2 == 1)</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupWHookEndAngleClosed</Name>
        <Text>Hook end - angle</Text>
        <TextId>1046</TextId>
        <Value>90</Value>
        <MinValue>0</MinValue>
        <MaxValue>179</MaxValue>
        <ValueType>Angle</ValueType>
        <Visible>AutoStirrupShape and WidthRebarCount > 0 and not DiamondShapeStirrup and (WidthRebarCount % 2 == 0)</Visible>
      </Parameter>
      <Parameter>
        <Name>Separator1</Name>
        <ValueType>Separator</ValueType>
        <Visible>AutoStirrupShape and WidthRebarCount > 0 and not DiamondShapeStirrup</Visible>
      </Parameter>
      
      <Parameter>
        <Name>StirrupLShape</Name>
        <Text> </Text>
        <TextId>1020</TextId>
        <Value>Settings for shape along length</Value>
        <ValueType>Text</ValueType>
        <Visible>AutoStirrupShape and LengthRebarCount > 0 and not DiamondShapeStirrup</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupLBendingRoller</Name>
        <Text>Bending roller</Text>
        <TextId>1039</TextId>
        <Value>-1</Value>
        <ValueType>ReinfBendingRoller</ValueType>
        <Visible>AutoStirrupShape and LengthRebarCount > 0 and not DiamondShapeStirrup and LengthRebarCount % 2 == 0</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupLHookStartLength</Name>
        <Text>Hook start - length</Text>
        <TextId>1043</TextId>
        <Value>127</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
        <Visible>AutoStirrupShape and LengthRebarCount > 0 and not DiamondShapeStirrup</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupLHookStartAngleOpen</Name>
        <Text>Hook start - angle</Text>
        <TextId>1044</TextId>
        <Value>90</Value>
        <ValueType>Angle</ValueType>
        <Visible>AutoStirrupShape and LengthRebarCount > 0 and not DiamondShapeStirrup and LengthRebarCount % 2 == 1</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupLHookStartAngleClosed</Name>
        <Text>Hook start - angle</Text>
        <TextId>1044</TextId>
        <Value>90</Value>
        <ValueType>Angle</ValueType>
        <MinValue>0</MinValue>
        <MaxValue>179</MaxValue>
        <Visible>AutoStirrupShape and LengthRebarCount > 0 and not DiamondShapeStirrup and LengthRebarCount % 2 == 0</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupLHookEndLength</Name>
        <Text>Hook end - length</Text>
        <TextId>1045</TextId>
        <Value>127</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
        <Visible>AutoStirrupShape and LengthRebarCount > 0 and not DiamondShapeStirrup</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupLHookEndAngleOpen</Name>
        <Text>Hook end - angle</Text>
        <TextId>1046</TextId>
        <Value>90</Value>
        <ValueType>Angle</ValueType>
        <Visible>AutoStirrupShape and LengthRebarCount > 0 and not DiamondShapeStirrup and LengthRebarCount % 2 == 1</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupLHookEndAngleClosed</Name>
        <Text>Hook end - angle</Text>
        <TextId>1046</TextId>
        <Value>90</Value>
        <MinValue>0</MinValue>
        <MaxValue>179</MaxValue>
        <ValueType>Angle</ValueType>
        <Visible>AutoStirrupShape and LengthRebarCount > 0 and not DiamondShapeStirrup and LengthRebarCount % 2 == 0</Visible>
      </Parameter>
      <Parameter>
        <Name>Separator1</Name>
        <ValueType>Separator</ValueType>
        <Visible>AutoStirrupShape and LengthRebarCount > 0 and not DiamondShapeStirrup</Visible>
      </Parameter>
      
      <Parameter>
        <Name>StirrupDShape</Name>
        <Text> </Text>
        <TextId>1020</TextId>
        <Value>Settings for diamong shape</Value>
        <ValueType>Text</ValueType>
        <Visible>AutoStirrupShape and DiamondShapeStirrup</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupDBendingRoller</Name>
        <Text>Bending roller</Text>
        <TextId>1039</TextId>
        <Value>-1</Value>
        <ValueType>ReinfBendingRoller</ValueType>
        <Visible>AutoStirrupShape and DiamondShapeStirrup</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupDHookStartLength</Name>
        <Text>Hook start - length</Text>
        <TextId>1043</TextId>
        <Value>127</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
        <Visible>AutoStirrupShape and DiamondShapeStirrup</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupDHookStartAngle</Name>
        <Text>Hook start - angle</Text>
        <TextId>1044</TextId>
        <Value>0</Value>
        <ValueType>Angle</ValueType>
        <MinValue>0</MinValue>
        <MaxValue>179</MaxValue>
        <Visible>AutoStirrupShape and DiamondShapeStirrup</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupDHookEndLength</Name>
        <Text>Hook end - length</Text>
        <TextId>1045</TextId>
        <Value>127</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
        <Visible>AutoStirrupShape and DiamondShapeStirrup</Visible>
      </Parameter>
      <Parameter>
        <Name>StirrupDHookEndAngle</Name>
        <Text>Hook end - angle</Text>
        <TextId>1046</TextId>
        <Value>0</Value>
        <MinValue>0</MinValue>
        <MaxValue>179</MaxValue>
        <ValueType>Angle</ValueType>
        <Visible>AutoStirrupShape and DiamondShapeStirrup</Visible>
      </Parameter>
      <Parameter>
        <Name>Separator1</Name>
        <ValueType>Separator</ValueType>
        <Visible>AutoStirrupShape and DiamondShapeStirrup</Visible>
      </Parameter>

      <Parameter>
        <Name>StirrupConcreteCoverFront</Name>
        <Text>Concrete cover - front</Text>
        <TextId>1049</TextId>
        <Value>25.4</Value>
        <ValueType>ReinfConcreteCover</ValueType>
      </Parameter>
      <Parameter>
        <Name>StirrupConcreteCoverBack</Name>
        <Text>Concrete cover - back</Text>
        <TextId>1050</TextId>
        <Value>25.4</Value>
        <ValueType>ReinfConcreteCover</ValueType>
      </Parameter>
      <Parameter>
        <Name>StirrupConcreteCoverLeft</Name>
        <Text>Concrete cover - left</Text>
        <TextId>1051</TextId>
        <Value>25.4</Value>
        <ValueType>ReinfConcreteCover</ValueType>
      </Parameter>
      <Parameter>
        <Name>StirrupConcreteCoverRight</Name>
        <Text>Concrete cover - right</Text>
        <TextId>1052</TextId>
        <Value>25.4</Value>
        <ValueType>ReinfConcreteCover</ValueType>
      </Parameter>

      <Parameter>
        <Name>Separator1</Name>
        <ValueType>Separator</ValueType>
      </Parameter>

      <Parameter>
        <Name>StirrupConcreteCoverBottom</Name>
        <Text>Concrete cover - bottom</Text>
        <TextId>1053</TextId>
        <Value>25.4</Value>
        <ValueType>ReinfConcreteCover</ValueType>
      </Parameter>
      <Parameter>
        <Name>StirrupConcreteCoverTop</Name>
        <Text>Concrete cover - top</Text>
        <TextId>1054</TextId>
        <Value>25.4</Value>
        <ValueType>ReinfConcreteCover</ValueType>
      </Parameter>
      
      <Parameter>
        <Name>Separator1</Name>
        <ValueType>Separator</ValueType>
      </Parameter>
      
      <Parameter>
        <Name>StirrupAreaCount</Name>
        <Text>Number of zones</Text>
        <TextId>1055</TextId>
        <Value>1</Value>
        <ValueType>Integer</ValueType>
        <MinValue>1</MinValue>
        <MaxValue>10</MaxValue>
      </Parameter>
      #include PrecastColumnStirrupArea.incpyp;1-10
    </Parameter>

    <Parameter>
      <Name>CornerRebarExpander</Name>
      <Text>Corner bar</Text>
      <TextId>1056</TextId>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>CornerRebarCount</Name>
        <Text>Number</Text>
        <TextId>1057</TextId>
        <Value>1</Value>
        <ValueList>1|2|3|5</ValueList>
        <ValueType>IntegerComboBox</ValueType>
      </Parameter>
      <Parameter>
        <Name>CornerRebarSpacing</Name>
        <Text>Spacing</Text>
        <TextId>1058</TextId>
        <Value>25.4</Value>
        <ValueType>Length</ValueType>
        <MinValue>0</MinValue>
        <Visible>CornerRebarCount > 1</Visible>
      </Parameter>
      <Parameter>
        <Name>CornerRebarDiameter</Name>
        <Text>Bar diameter</Text>
        <TextId>1041</TextId>
        <Value>-1</Value>
        <ValueType>ReinfBarDiameter</ValueType>
      </Parameter>
      <Parameter>
        <Name>CornerRebarConcreteGrade</Name>
        <Text>Concrete grade</Text>
        <TextId>1037</TextId>
        <Value>-1</Value>
        <ValueType>ReinfConcreteGrade</ValueType>
        <Visible>False</Visible>
      </Parameter>
      <Parameter>
        <Name>CornerRebarSteelGrade</Name>
        <Text>Steel grade</Text>
        <TextId>1038</TextId>
        <Value>-1</Value>
        <ValueType>ReinfSteelGrade</ValueType>
        <Visible>False</Visible>
      </Parameter>
      <Parameter>
        <Name>CornerRebarConcreteCoverBottom</Name>
        <Text>Concrete cover - bottom</Text>
        <TextId>1053</TextId>
        <Value>25.4</Value>
        <ValueType>ReinfConcreteCover</ValueType>
      </Parameter>
      <Parameter>
        <Name>CornerRebarConcreteCoverTop</Name>
        <Text>Concrete cover - top</Text>
        <TextId>1054</TextId>
        <Value>25.4</Value>
        <ValueType>ReinfConcreteCover</ValueType>
      </Parameter>
    </Parameter>

    <Parameter>
      <Name>WidthRebarExpander</Name>
      <Text>Longitudinal bars on width</Text>
      <TextId>1059</TextId>
      <Value>True</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>WidthRebarCount</Name>
        <Text>Number</Text>
        <TextId>1057</TextId>
        <Value>0</Value>
        <ValueType>Integer</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>WidthRebarDiameter</Name>
        <Text>Bar diameter</Text>
        <TextId>1041</TextId>
        <Value>-1</Value>
        <ValueType>ReinfBarDiameter</ValueType>
      </Parameter>
      <Parameter>
        <Name>WidthRebarConcreteGrade</Name>
        <Text>Concrete grade</Text>
        <TextId>1037</TextId>
        <Value>-1</Value>
        <ValueType>ReinfConcreteGrade</ValueType>
        <Visible>False</Visible>
      </Parameter>
      <Parameter>
        <Name>WidthRebarSteelGrade</Name>
        <Text>Steel grade</Text>
        <TextId>1038</TextId>
        <Value>-1</Value>
        <ValueType>ReinfSteelGrade</ValueType>
        <Visible>False</Visible>
      </Parameter>
      <Parameter>
        <Name>WidthRebarConcreteCoverBottom</Name>
        <Text>Concrete cover - bottom</Text>
        <TextId>1053</TextId>
        <Value>25.4</Value>
        <ValueType>ReinfConcreteCover</ValueType>
      </Parameter>
      <Parameter>
        <Name>WidthRebarConcreteCoverTop</Name>
        <Text>Concrete cover - top</Text>
        <TextId>1054</TextId>
        <Value>25.4</Value>
        <ValueType>ReinfConcreteCover</ValueType>
      </Parameter>
    </Parameter>

    <Parameter>
      <Name>LengthRebarExpander</Name>
      <Text>Longitudinal bars on length</Text>
      <TextId>1060</TextId>
      <Value>True</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>LengthRebarCount</Name>
        <Text>Number</Text>
        <TextId>1057</TextId>
        <Value>0</Value>
        <ValueType>Integer</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>LengthRebarDiameter</Name>
        <Text>Bar diameter</Text>
        <TextId>1041</TextId>
        <Value>-1</Value>
        <ValueType>ReinfBarDiameter</ValueType>
      </Parameter>
      <Parameter>
        <Name>LengthRebarConcreteGrade</Name>
        <Text>Concrete grade</Text>
        <TextId>1037</TextId>
        <Value>-1</Value>
        <ValueType>ReinfConcreteGrade</ValueType>
        <Visible>False</Visible>
      </Parameter>
      <Parameter>
        <Name>LengthRebarSteelGrade</Name>
        <Text>Steel grade</Text>
        <TextId>1038</TextId>
        <Value>-1</Value>
        <ValueType>ReinfSteelGrade</ValueType>
        <Visible>False</Visible>
      </Parameter>
      <Parameter>
        <Name>LengthRebarConcreteCoverBottom</Name>
        <Text>Concrete cover - bottom</Text>
        <TextId>1053</TextId>
        <Value>25.4</Value>
        <ValueType>ReinfConcreteCover</ValueType>
      </Parameter>
      <Parameter>
        <Name>LengthRebarConcreteCoverTop</Name>
        <Text>Concrete cover - top</Text>
        <TextId>1054</TextId>
        <Value>25.4</Value>
        <ValueType>ReinfConcreteCover</ValueType>
      </Parameter>
    </Parameter>
  </Page>
  <!--Fixtures-->
  <Page>
    <Name>Page6</Name>
    <Text>Fixtures</Text>
    <TextId>1061</TextId>

    <Parameter>
      <Name>TopFixtureExpander</Name>
      <Text>Top fixture</Text>
      <TextId>1062</TextId>
      <Value>False</Value>
      <ValueType>Expander</ValueType>

      <Parameter>
        <Name>TopPointFixtureCheckbox</Name>
        <Text>Top fixture</Text>
        <TextId>1062</TextId>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
      </Parameter>
      <Parameter>
        <Name>TopPointFixture</Name>
        <Text>Point fixture</Text>
        <TextId>1063</TextId>
        <Value>FixtureProperties(PathShortcut()Group()Element())</Value>
        <ValueType>Fixture</ValueType>
        <Visible>TopPointFixtureCheckbox == True</Visible>
      </Parameter>
      <Parameter>
        <Name>Separator8</Name>
        <ValueType>Separator</ValueType>
        <Visible>TopPointFixtureCheckbox == True</Visible>
      </Parameter>
      <Parameter>
        <Name>TopFixtureOffsetZ</Name>
        <Text>Z offset</Text>
        <TextId>1064</TextId>
        <Value>0.0</Value>
        <ValueType>Length</ValueType>
        <Visible>TopPointFixtureCheckbox == True</Visible>
      </Parameter>
      <Parameter>
        <Name>RotationAnglesTopPointFixtureRow</Name>
        <Text>Rotation angles</Text>
        <TextId>1065</TextId>
        <Value>False</Value>
        <ValueType>Row</ValueType>
        <Visible>TopPointFixtureCheckbox == True</Visible>
        #include RotationAngles.incpyp;TopPointFixture
      </Parameter>
    </Parameter>
    
    <Parameter>
      <Name>SideFixtureExpander</Name>
      <Text>Side fixtures</Text>
      <TextId>1066</TextId>
      <Value>False</Value>
      <ValueType>Expander</ValueType>

      <Parameter>
        <Name>FixturePlacementMethod</Name>
        <Text>Fixture placement method</Text>
        <TextId>1067</TextId>
        <Value>1</Value>
        <ValueType>RadioButtonGroup</ValueType>
        <Parameter>
          <Name>RadioButton9</Name>
          <Text>custom</Text>
          <TextId>1068</TextId>
          <Value>0</Value>
          <ValueType>RadioButton</ValueType>
        </Parameter>
        <Parameter>
          <Name>RadioButton10</Name>
          <Text>center of gravity</Text>
          <TextId>1069</TextId>
          <Value>1</Value>
          <ValueType>RadioButton</ValueType>
        </Parameter>
      </Parameter>

      <Parameter>
        <Name>Separator5</Name>
        <ValueType>Separator</ValueType>
      </Parameter>
      <Parameter>
        <Name>PointFixtureCheckbox</Name>
        <Text>Point fixture</Text>
        <TextId>1063</TextId>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Visible>FixturePlacementMethod == 1</Visible>
      </Parameter>
      <Parameter>
        <Name>PointFixture</Name>
        <Text>Point fixture</Text>
        <TextId>1063</TextId>
        <Value>FixtureProperties(PathShortcut()Group()Element())</Value>
        <ValueType>Fixture</ValueType>
        <Visible>PointFixtureCheckbox == True or FixturePlacementMethod == 0</Visible>
      </Parameter>
      <Parameter>
        <Name>PointFixtureOffsetZ</Name>
        <Text>Z offset</Text>
        <TextId>1064</TextId>
        <Value>0.0</Value>
        <ValueType>Length</ValueType>
        <Visible>PointFixtureCheckbox == True and FixturePlacementMethod == 1</Visible>
        <MinValue>-ColumnHeight/2+FixtureMinDistanceBetween+PointFixture2OffsetZ</MinValue>
      </Parameter>
      <Parameter>
        <Name>RotationAnglesPointFixtureRow</Name>
        <Text>Rotation angles</Text>
        <TextId>1065</TextId>
        <Value>False</Value>
        <ValueType>Row</ValueType>
        <Visible>PointFixtureCheckbox == True</Visible>
        #include RotationAngles.incpyp;PointFixture
      </Parameter>

      <Parameter>
        <Name>Separator6</Name>
        <ValueType>Separator</ValueType>
        <Visible>FixturePlacementMethod == 1</Visible>
      </Parameter>
      <Parameter>
        <Name>PointFixture2Checkbox</Name>
        <Text>Point fixture 2</Text>
        <TextId>1070</TextId>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Visible>FixturePlacementMethod == 1</Visible>
      </Parameter>
      <Parameter>
        <Name>PointFixture2</Name>
        <Text>Point fixture 2</Text>
        <TextId>1070</TextId>
        <Value>FixtureProperties(PathShortcut()Group()Element())</Value>
        <ValueType>Fixture</ValueType>
        <Visible>PointFixture2Checkbox == True and FixturePlacementMethod == 1</Visible>
      </Parameter>
      <Parameter>
        <Name>PointFixture2OffsetZ</Name>
        <Text>Z offset</Text>
        <TextId>1064</TextId>
        <Value>0.0</Value>
        <ValueType>Length</ValueType>
        <Visible>PointFixtureCheckbox == True and FixturePlacementMethod == 1</Visible>
        <MaxValue>ColumnHeight/2-FixtureMinDistanceBetween+PointFixtureOffsetZ</MaxValue>
      </Parameter>
      <Parameter>
        <Name>RotationAnglesPointFixture2Row</Name>
        <Text>Rotation angles</Text>
        <TextId>1065</TextId>
        <Value>False</Value>
        <ValueType>Row</ValueType>
        <Visible>PointFixture2Checkbox == True and FixturePlacementMethod == 1</Visible>
        #include RotationAngles.incpyp;PointFixture2
      </Parameter>
      <Parameter>
        <Name>Separator7</Name>
        <ValueType>Separator</ValueType>
      </Parameter>


      <Parameter>
        <Name>FixturesCoordCount</Name>
        <Text>Number of fixtures</Text>
        <TextId>1071</TextId>
        <Value>2</Value>
        <MinValue>1</MinValue>
        <MaxValue>100</MaxValue>
        <ValueType>Integer</ValueType>
        <Visible>FixturePlacementMethod == 0</Visible>
      </Parameter>
      <Parameter>
        <Name>RowCoordinates</Name>
        <Text> </Text>
        <TextId>1020</TextId>
        <ValueType>Row</ValueType>
        <Visible>False</Visible>
        <Parameter>
          <Name>X</Name>
          <Value>X</Value>
          <Visible>False</Visible>
          <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
          <Name>Y</Name>
          <Value>Y</Value>
          <Visible>False</Visible>
          <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
          <Name>Z</Name>
          <Value>Z</Value>
          <Visible>False</Visible>
          <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>FixturesPlacementPoints</Name>
        <Text>Coordinate</Text>
        <TextId>1072</TextId>
        <Value>[[0 for x in range(3)] for y in range(2)]</Value>
        <ValueType>Length</ValueType>
        <Dimensions>FixturesCoordCount,3</Dimensions>
        <Visible>False</Visible>
      </Parameter>
      #include PrecastColumnFixtureSettings.incpyp;1-10
      <Parameter>
        <Name>SideFixtureEdge</Name>
        <Text>Edge of column</Text>
        <TextId>1073</TextId>
        <Value>1</Value>
        <ValueType>RadioButtonGroup</ValueType>
        <Visible>FixturePlacementMethod == 1</Visible>
        <Parameter>
          <Name>RadioButton0</Name>
          <Text>left</Text>
          <TextId>1074</TextId>
          <Value>0</Value>
          <ValueType>RadioButton</ValueType>
        </Parameter>
        <Parameter>
          <Name>RadioButton1</Name>
          <Text>right</Text>
          <TextId>1075</TextId>
          <Value>1</Value>
          <ValueType>RadioButton</ValueType>
        </Parameter>
        <Parameter>
          <Name>RadioButton2</Name>
          <Text>top</Text>
          <TextId>1076</TextId>
          <Value>2</Value>
          <ValueType>RadioButton</ValueType>
        </Parameter>
        <Parameter>
          <Name>RadioButton3</Name>
          <Text>bottom</Text>
          <TextId>1077</TextId>
          <Value>3</Value>
          <ValueType>RadioButton</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>FixtureOffsetX</Name>
        <Text>X offset</Text>
        <TextId>1078</TextId>
        <Value>0.0</Value>
        <ValueType>Length</ValueType>
        <Visible>FixturePlacementMethod == 1</Visible>
      </Parameter>
      <Parameter>
        <Name>FixtureOffsetY</Name>
        <Text>Y offset</Text>
        <TextId>1079</TextId>
        <Value>0.0</Value>
        <ValueType>Length</ValueType>
        <Visible>FixturePlacementMethod == 1</Visible>
      </Parameter>
      <Parameter>
        <Name>FixtureMinDistanceToEdge</Name>
        <Text>Min distance to edge</Text>
        <TextId>1080</TextId>
        <Value>254.0</Value>
        <ValueType>Length</ValueType>
        <Visible>FixturePlacementMethod == 1</Visible>
      </Parameter>
      <Parameter>
        <Name>FixtureMinDistanceBetween</Name>
        <Text>Min distance between</Text>
        <TextId>1081</TextId>
        <Value>254.0</Value>
        <ValueType>Length</ValueType>
        <Visible>FixturePlacementMethod == 1</Visible>
      </Parameter>
    </Parameter>
  </Page>
</Element>