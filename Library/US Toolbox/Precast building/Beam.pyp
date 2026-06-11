<?xml version="1.0" encoding="utf-8"?>
<Element>
	<Script>
		<Name>AllbauParts\PrecastBeam.py</Name>
		<Title>Beam</Title>
		<TextId>1000</TextId>
		<Version>1.0.10.2</Version>
		<ReadLastInput>True</ReadLastInput>
	</Script>
	<SubElement>
		<PyP>LongitudinalRebar.pypsub</PyP>
		<PageIndex>1</PageIndex>
		<ID>LongitudinalRebarStem</ID>
	</SubElement>

	<SubElement>
		<PyP>LedgeStirrups.pypsub</PyP>
		<PageIndex>1</PageIndex>
		<ID>LedgeStirrups</ID>
	</SubElement>
	<SubElement>
		<PyP>LongitudinalRebar.pypsub</PyP>
		<PageIndex>1</PageIndex>
		<ID>LongitudinalRebarLeftLedge</ID>
	</SubElement>
	<SubElement>
		<PyP>LongitudinalRebar.pypsub</PyP>
		<PageIndex>1</PageIndex>
		<ID>LongitudinalRebarRightLedge</ID>
	</SubElement>

	<SubElement>
		<PyP>DapReinf.pypsub</PyP>
		<PageIndex>1</PageIndex>
		<ID>DapReinfStart</ID>
	</SubElement>
	<SubElement>
		<PyP>DapReinf.pypsub</PyP>
		<PageIndex>1</PageIndex>
		<ID>DapReinfEnd</ID>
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
			<Name>isReinforcementOff</Name>
			<Text>Turn off reinforcement</Text>
			<TextId>1008</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>
		<!-- Additional crutch for text document with all the values being
                rewrited if nothing else is changed -->
		<Parameter>
			<Name>HiddenValue</Name>
			<Text>Hidden testing value</Text>
			<TextId>1009</TextId>
			<Value>0</Value>
			<ValueType>Integer</ValueType>
			<Visible>False</Visible>
		</Parameter>

		<Parameter>
			<Name>GeometryExpander</Name>
			<Text>Geometry</Text>
			<TextId>1010</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>BeamLength</Name>
				<Text>Beam length</Text>
				<TextId>1011</TextId>
				<Value>2032</Value>
				<MinValue>0</MinValue>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>BeamWidth</Name>
				<Text>Beam width</Text>
				<TextId>1012</TextId>
				<Value>381</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>BeamHeight</Name>
				<Text>Beam height</Text>
				<TextId>1013</TextId>
				<Value>381</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>Separator1</Name>
				<ValueType>Separator</ValueType>
			</Parameter>

			<Parameter>
				<Name>LeftCutCheckbox</Name>
				<Text>Left ledge</Text>
				<TextId>1014</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>LeftCutLength</Name>
				<Text>Left ledge length</Text>
				<TextId>1015</TextId>
				<Value>2032</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<MaxValue>BeamLength</MaxValue>
				<Enable>LeftCutCheckbox == True</Enable>
			</Parameter>
			<Parameter>
				<Name>LeftCutWidth</Name>
				<Text>Left ledge width</Text>
				<TextId>1016</TextId>
				<Value>127</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<MaxValue>BeamWidth - RightCutWidth - 1</MaxValue>
				<Enable>LeftCutCheckbox == True</Enable>
			</Parameter>
			<Parameter>
				<Name>LeftCutHeight</Name>
				<Text>Left ledge height</Text>
				<TextId>1017</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<MaxValue>BeamHeight</MaxValue>
				<Enable>LeftCutCheckbox == True</Enable>
			</Parameter>
			<Parameter>
				<Name>LeftCutOffset</Name>
				<Text>Left ledge offset</Text>
				<TextId>1018</TextId>
				<Value>0</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<MaxValue>BeamLength - LeftCutLength</MaxValue>
				<Enable>LeftCutCheckbox == True</Enable>
			</Parameter>
			<Parameter>
				<Name>LeftCutBottomLevel</Name>
				<Text>Left ledge bottom level</Text>
				<TextId>1019</TextId>
				<Value>0</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<MaxValue>BeamHeight - LeftCutHeight</MaxValue>
				<Enable>LeftCutCheckbox == True</Enable>
			</Parameter>
			<Parameter>
				<Name>Separator1</Name>
				<ValueType>Separator</ValueType>
			</Parameter>

			<Parameter>
				<Name>RightCutCheckbox</Name>
				<Text>Right ledge</Text>
				<TextId>1020</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>RightCutLength</Name>
				<Text>Right ledge length</Text>
				<TextId>1021</TextId>
				<Value>2032</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<MaxValue>BeamLength</MaxValue>
				<Enable>RightCutCheckbox == True</Enable>
			</Parameter>
			<Parameter>
				<Name>RightCutWidth</Name>
				<Text>Right ledge width</Text>
				<TextId>1022</TextId>
				<Value>127</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<MaxValue>BeamWidth - LeftCutWidth -1 </MaxValue>
				<Enable>RightCutCheckbox == True</Enable>
			</Parameter>
			<Parameter>
				<Name>RightCutHeight</Name>
				<Text>Right ledge height</Text>
				<TextId>1023</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<MaxValue>BeamHeight</MaxValue>
				<Enable>RightCutCheckbox == True</Enable>
			</Parameter>
			<Parameter>
				<Name>RightCutOffset</Name>
				<Text>Right ledge offset</Text>
				<TextId>1024</TextId>
				<Value>0</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<MaxValue>BeamLength - RightCutLength</MaxValue>
				<Enable>RightCutCheckbox == True</Enable>
			</Parameter>
			<Parameter>
				<Name>RightCutBottomLevel</Name>
				<Text>Right ledge bottom level</Text>
				<TextId>1025</TextId>
				<Value>0</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<MaxValue>BeamHeight - RightCutHeight</MaxValue>
				<Enable>RightCutCheckbox == True</Enable>
			</Parameter>

			<Parameter>
				<Name>Separator1</Name>
				<ValueType>Separator</ValueType>
			</Parameter>
			<Parameter>
				<Name>WithSupportStart</Name>
				<Text>Dap at start</Text>
				<TextId>1026</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>WithSupportEnd</Name>
				<Text>Dap at end</Text>
				<TextId>1027</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>UseDifferentDapReinfSettings</Name>
				<Text>Use different dap reinf settings</Text>
				<TextId>1028</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>

		</Parameter>
		<Parameter>
			<Name>DapStartExpander</Name>
			<Text>Dap - start</Text>
			<TextId>1029</TextId>
			<Value>False</Value>
			<Visible>WithSupportStart == True</Visible>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>CreateSupportStartReinforcement</Name>
				<Text>Create dap reinforcement</Text>
				<TextId>1030</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>

			<Parameter>
				<Name>Support_Start_Length</Name>
				<Text>Length</Text>
				<TextId>1031</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>Support_Start_Height</Name>
				<Text>Height</Text>
				<TextId>1032</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
			</Parameter>
		</Parameter>
		<Parameter>
			<Name>DapEndExpander</Name>
			<Text>Dap - end</Text>
			<TextId>1033</TextId>
			<Value>False</Value>
			<Visible>WithSupportEnd == True</Visible>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>CreateSupportEndReinforcement</Name>
				<Text>Create dap reinforcement</Text>
				<TextId>1030</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>

			<Parameter>
				<Name>Support_End_Length</Name>
				<Text>Length</Text>
				<TextId>1031</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>Support_End_Height</Name>
				<Text>Height</Text>
				<TextId>1032</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
			</Parameter>
		</Parameter>
	</Page>

	<Page>
		<Name>Page3</Name>
		<Text>Stem stirrups</Text>
		<TextId>1034</TextId>

		<Parameter>
			<Name>Expander2</Name>
			<Text>Reinforcement</Text>
			<TextId>1035</TextId>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>ConcreteGradeStem</Name>
				<Text>Concrete grade</Text>
				<TextId>1036</TextId>
				<Value>4</Value>
				<ValueType>ReinfConcreteGrade</ValueType>
			</Parameter>
			<Parameter>
				<Name>SteelGradeStem</Name>
				<Text>Steel grade</Text>
				<TextId>1037</TextId>
				<Value>4</Value>
				<ValueType>ReinfSteelGrade</ValueType>
			</Parameter>
			<Parameter>
				<Name>DiameterStem</Name>
				<Text>Bar diameter</Text>
				<TextId>1038</TextId>
				<Value>10.0</Value>
				<ValueType>ReinfBarDiameter</ValueType>
			</Parameter>
			<Parameter>
				<Name>BendingRollerStem</Name>
				<Text>Bending roller</Text>
				<TextId>1039</TextId>
				<Value>4.0</Value>
				<ValueType>ReinfBendingRoller</ValueType>
			</Parameter>
			<Parameter>
				<Name>HookLengthStem</Name>
				<Text>Hook length</Text>
				<TextId>1040</TextId>
				<Value>0.</Value>
				<ValueType>Length</ValueType>
			</Parameter>

			<Parameter>
				<Name>Separator3</Name>
				<ValueType>Separator</ValueType>
			</Parameter>
			<Parameter>
				<Name>ConcreteCoverLeftStem</Name>
				<Text>Concrete cover left</Text>
				<TextId>1041</TextId>
				<Value>25.4</Value>
				<ValueType>ReinfConcreteCover</ValueType>
			</Parameter>
			<Parameter>
				<Name>ConcreteCoverRightStem</Name>
				<Text>Concrete cover right</Text>
				<TextId>1042</TextId>
				<Value>25.4</Value>
				<ValueType>ReinfConcreteCover</ValueType>
			</Parameter>
			<Parameter>
				<Name>ConcreteCoverTopStem</Name>
				<Text>Concrete cover top</Text>
				<TextId>1043</TextId>
				<Value>25.4</Value>
				<ValueType>ReinfConcreteCover</ValueType>
			</Parameter>
			<Parameter>
				<Name>ConcreteCoverBottomStem</Name>
				<Text>Concrete cover bottom</Text>
				<TextId>1044</TextId>
				<Value>25.4</Value>
				<ValueType>ReinfConcreteCover</ValueType>
			</Parameter>
			<Parameter>
				<Name>Separator4</Name>
				<ValueType>Separator</ValueType>
			</Parameter>

			<Parameter>
				<Name>StirrupTypeStem</Name>
				<Text>Stirrup type</Text>
				<TextId>1045</TextId>
				<Value>0</Value>
				<ValueType>RadioButtonGroup</ValueType>
				<Parameter>
					<Name>RadioButton6</Name>
					<Text>Normal</Text>
					<TextId>1046</TextId>
					<Value>0</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
				<Parameter>
					<Name>RadioButton7</Name>
					<Text>Column</Text>
					<TextId>1047</TextId>
					<Value>1</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
				<Parameter>
					<Name>RadioButton8</Name>
					<Text>Torsion</Text>
					<TextId>1048</TextId>
					<Value>2</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
				<Parameter>
					<Name>RadioButton9</Name>
					<Text>Open stirrup (up)</Text>
					<TextId>1049</TextId>
					<Value>3</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
				<Parameter>
					<Name>RadioButton10</Name>
					<Text>Open stirrup (down)</Text>
					<TextId>1050</TextId>
					<Value>4</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
			</Parameter>
		</Parameter>
		<Parameter>
			<Name>Expander3</Name>
			<Text>Area 1</Text>
			<TextId>1051</TextId>
			<ValueType>Expander</ValueType>


			<Parameter>
				<Name>ConcreteCoverStartStem</Name>
				<Text>Concrete cover start</Text>
				<TextId>1052</TextId>
				<Value>25.4</Value>
				<ValueType>ReinfConcreteCover</ValueType>
			</Parameter>
			<Parameter>
				<Name>StemPlaceArea1</Name>
				<Text>Area 1</Text>
				<TextId>1051</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>LengthArea1Stem</Name>
				<Text>Length</Text>
				<TextId>1031</TextId>
				<Value>406.4</Value>
				<ValueType>Length</ValueType>
				<Enable>StemPlaceArea1 == True</Enable>
			</Parameter>
			<Parameter>
				<Name>SpacingArea1Stem</Name>
				<Text>Spacing</Text>
				<TextId>1053</TextId>
				<Value>76.2</Value>
				<ValueType>Length</ValueType>
				<Enable>StemPlaceArea1 == True</Enable>
			</Parameter>
			<Parameter>
				<Name>DiameterArea1Stem</Name>
				<Text>Bar diameter</Text>
				<TextId>1038</TextId>
				<Value>8.0</Value>
				<ValueType>ReinfBarDiameter</ValueType>
				<Enable>StemPlaceArea1 == True</Enable>
			</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander4</Name>
			<Text>Area 2</Text>
			<TextId>1054</TextId>
			<ValueType>Expander</ValueType>


			<Parameter>
				<Name>StemPlaceArea2</Name>
				<Text>Area 2</Text>
				<TextId>1054</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>LengthArea2Stem</Name>
				<Text>Length</Text>
				<TextId>1031</TextId>
				<Value>406.4</Value>
				<ValueType>Length</ValueType>
				<Enable>StemPlaceArea2 == True</Enable>
			</Parameter>
			<Parameter>
				<Name>SpacingArea2Stem</Name>
				<Text>Spacing</Text>
				<TextId>1053</TextId>
				<Value>152.4</Value>
				<ValueType>Length</ValueType>
				<Enable>StemPlaceArea2 == True</Enable>
			</Parameter>
			<Parameter>
				<Name>DiameterArea2Stem</Name>
				<Text>Bar diameter</Text>
				<TextId>1038</TextId>
				<Value>10.0</Value>
				<ValueType>ReinfBarDiameter</ValueType>
				<Enable>StemPlaceArea2 == True</Enable>
			</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander5</Name>
			<Text>Area 3</Text>
			<TextId>1055</TextId>
			<ValueType>Expander</ValueType>


			<Parameter>
				<Name>StemPlaceArea3</Name>
				<Text>Area 3</Text>
				<TextId>1055</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>SpacingArea3Stem</Name>
				<Text>Spacing</Text>
				<TextId>1053</TextId>
				<Value>254.0</Value>
				<ValueType>Length</ValueType>
				<Enable>StemPlaceArea3 == True</Enable>
			</Parameter>
			<Parameter>
				<Name>DiameterArea3Stem</Name>
				<Text>Bar diameter</Text>
				<TextId>1038</TextId>
				<Value>10.0</Value>
				<ValueType>ReinfBarDiameter</ValueType>
				<Enable>StemPlaceArea3 == True</Enable>
			</Parameter>
		</Parameter>


		<Parameter>
			<Name>Expander6</Name>
			<Text>Area 4</Text>
			<TextId>1056</TextId>
			<ValueType>Expander</ValueType>


			<Parameter>
				<Name>SameAsLeftEndStem</Name>
				<Text>Same as left end</Text>
				<TextId>1057</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>StemPlaceArea4</Name>
				<Text>Area 4</Text>
				<TextId>1056</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
				<Enable>SameAsLeftEndStem == False</Enable>
			</Parameter>
			<Parameter>
				<Name>LengthArea4Stem</Name>
				<Text>Length</Text>
				<TextId>1031</TextId>
				<Value>406.4</Value>
				<ValueType>Length</ValueType>
				<Enable>SameAsLeftEndStem == False and StemPlaceArea4 == True</Enable>
			</Parameter>
			<Parameter>
				<Name>SpacingArea4Stem</Name>
				<Text>Spacing</Text>
				<TextId>1053</TextId>
				<Value>152.4</Value>
				<ValueType>Length</ValueType>
				<Enable>SameAsLeftEndStem == False and StemPlaceArea4 == True</Enable>
			</Parameter>
			<Parameter>
				<Name>DiameterArea4Stem</Name>
				<Text>Bar diameter</Text>
				<TextId>1038</TextId>
				<Value>10.0</Value>
				<ValueType>ReinfBarDiameter</ValueType>
				<Enable>SameAsLeftEndStem == False and StemPlaceArea4 == True</Enable>
			</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander7</Name>
			<Text>Area 5</Text>
			<TextId>1058</TextId>
			<ValueType>Expander</ValueType>


			<Parameter>
				<Name>ConcreteCoverEndStem</Name>
				<Text>Concrete cover end</Text>
				<TextId>1059</TextId>
				<Value>25.4</Value>
				<ValueType>ReinfConcreteCover</ValueType>
				<Enable>SameAsLeftEndStem == False</Enable>
			</Parameter>
			<Parameter>
				<Name>StemPlaceArea5</Name>
				<Text>Area 5</Text>
				<TextId>1058</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
				<Enable>SameAsLeftEndStem == False</Enable>
			</Parameter>
			<Parameter>
				<Name>LengthArea5Stem</Name>
				<Text>Length</Text>
				<TextId>1031</TextId>
				<Value>406.4</Value>
				<ValueType>Length</ValueType>
				<Enable>SameAsLeftEndStem == False and StemPlaceArea5 == True</Enable>
			</Parameter>
			<Parameter>
				<Name>SpacingArea5Stem</Name>
				<Text>Spacing</Text>
				<TextId>1053</TextId>
				<Value>76.2</Value>
				<ValueType>Length</ValueType>
				<Enable>SameAsLeftEndStem == False and StemPlaceArea5 == True</Enable>
			</Parameter>
			<Parameter>
				<Name>DiameterArea5Stem</Name>
				<Text>Bar diameter</Text>
				<TextId>1038</TextId>
				<Value>10.0</Value>
				<ValueType>ReinfBarDiameter</ValueType>
				<Enable>SameAsLeftEndStem == False and StemPlaceArea5 == True</Enable>
			</Parameter>
		</Parameter>
	</Page>

	<Page>
		<Name>Page6</Name>
		<Text>Strand Pattern</Text>
		<TextId>1060</TextId>

		<Parameter>
			<Name>Picture2</Name>
			<Value>PrecastBeam_StrandTemplate.png</Value>
			<Orientation>Middle</Orientation>
			<ValueType>Picture</ValueType>
		</Parameter>

		<Parameter>
			<Name>GridSpacingAlongX</Name>
			<Text>Grid spacing along X</Text>
			<TextId>1061</TextId>
			<Value>5*0.8", 3*0.9", 5*1' 0.1"</Value>
			<ValueType>String</ValueType>
		</Parameter>
		<Parameter>
			<Name>GridSpacingAlongY</Name>
			<Text>Grid spacing along Y</Text>
			<TextId>1062</TextId>
			<Value>5*0.8", 3*0.9", 5*1' 0.1"</Value>
			<ValueType>String</ValueType>
		</Parameter>

		<Parameter>
			<Name>ConcreteCoverStartStrandPattern</Name>
			<Text>Concrete cover start</Text>
			<TextId>1052</TextId>
			<Value>50.8</Value>
			<ValueType>ReinfConcreteCover</ValueType>
		</Parameter>
		<Parameter>
			<Name>ConcreteCoverEndStrandPattern</Name>
			<Text>Concrete cover end</Text>
			<TextId>1059</TextId>
			<Value>50.8</Value>
			<ValueType>ReinfConcreteCover</ValueType>
		</Parameter>

		<Parameter>
			<Name>StrandConcreteGrade</Name>
			<Text>Concrete grade</Text>
			<TextId>1036</TextId>
			<Value>-1</Value>
			<ValueType>ReinfConcreteGrade</ValueType>
		</Parameter>
		<Parameter>
			<Name>StrandSteelGrade</Name>
			<Text>Steel grade</Text>
			<TextId>1037</TextId>
			<Value>4</Value>
			<ValueType>ReinfSteelGrade</ValueType>
		</Parameter>
		<Parameter>
			<Name>StrandRowsCount</Name>
			<Text>Number of rows</Text>
			<TextId>1063</TextId>
			<Value>0</Value>
			<MinValue>0</MinValue>
			<MaxValue>10</MaxValue>
			<ValueType>Integer</ValueType>
		</Parameter>
    #include PrecastBeamStrandTemplateCount.incpyp;1-10
	</Page>

	<Page>
		<Name>Page7</Name>
		<Text>Fixtures</Text>
		<TextId>1064</TextId>

		<Parameter>
			<Name>FixturePlacementMethod</Name>
			<Text>Fixture placement method</Text>
			<TextId>1065</TextId>
			<Value>1</Value>
			<ValueType>RadioButtonGroup</ValueType>
			<Parameter>
				<Name>RadioButton11</Name>
				<Text>custom</Text>
				<TextId>1066</TextId>
				<Value>0</Value>
				<ValueType>RadioButton</ValueType>
			</Parameter>
			<Parameter>
				<Name>RadioButton12</Name>
				<Text>center of gravity</Text>
				<TextId>1067</TextId>
				<Value>1</Value>
				<ValueType>RadioButton</ValueType>
			</Parameter>
		</Parameter>

		<Parameter>
			<Name>Separator5</Name>
			<ValueType>Separator</ValueType>
		</Parameter>
		<Parameter>
			<Name>PointFixture</Name>
			<Text>Point fixture</Text>
			<TextId>1068</TextId>
			<Value>FixtureProperties(PathShortcut()Group()Element())</Value>
			<ValueType>Fixture</ValueType>
		</Parameter>

		<Parameter>
			<Name>Separator6</Name>
			<ValueType>Separator</ValueType>
		</Parameter>
		<Parameter>
			<Name>PointFixture2</Name>
			<Text>Point fixture 2</Text>
			<TextId>1069</TextId>
			<Value>FixtureProperties(PathShortcut()Group()Element())</Value>
			<ValueType>Fixture</ValueType>
			<Visible>FixturePlacementMethod == 1</Visible>
		</Parameter>
		<Parameter>
			<Name>Separator7</Name>
			<ValueType>Separator</ValueType>
		</Parameter>


		<Parameter>
			<Name>FixturesCoordCount</Name>
			<Text>Number of coordinates</Text>
			<TextId>1070</TextId>
			<Value>2</Value>
			<MinValue>1</MinValue>
			<MaxValue>100</MaxValue>
			<ValueType>Integer</ValueType>
			<Visible>FixturePlacementMethod == 0</Visible>
		</Parameter>
		<Parameter>
			<Name>RowCoordinates</Name>
			<Text> </Text>
			<TextId>1071</TextId>
			<ValueType>Row</ValueType>
			<Visible>FixturePlacementMethod == 0</Visible>
			<Parameter>
				<Name>X</Name>
				<Value>X</Value>
				<ValueType>Text</ValueType>
			</Parameter>
			<Parameter>
				<Name>Y</Name>
				<Value>Y</Value>
				<ValueType>Text</ValueType>
			</Parameter>
			<Parameter>
				<Name>Z</Name>
				<Value>Z</Value>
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
			<Visible>FixturePlacementMethod == 0</Visible>
		</Parameter>


		<Parameter>
			<Name>DistanceFromTheEnd</Name>
			<Text>Distance from the end</Text>
			<TextId>1073</TextId>
			<Value>254.0</Value>
			<ValueType>Length</ValueType>
			<Visible>FixturePlacementMethod == 1</Visible>
		</Parameter>
		<Parameter>
			<Name>FixtureOffsetZ</Name>
			<Text>Z offset</Text>
			<TextId>1074</TextId>
			<Value>0.0</Value>
			<ValueType>Length</ValueType>
			<Visible>FixturePlacementMethod == 1</Visible>
		</Parameter>
		<Parameter>
			<Name>FixtureMinDistanceToEdge</Name>
			<Text>Min distance to edge</Text>
			<TextId>1075</TextId>
			<Value>254.0</Value>
			<ValueType>Length</ValueType>
			<Visible>FixturePlacementMethod == 1</Visible>
		</Parameter>
		<Parameter>
			<Name>FixtureMinDistanceBetween</Name>
			<Text>Min distance between</Text>
			<TextId>1076</TextId>
			<Value>254.0</Value>
			<ValueType>Length</ValueType>
			<Visible>FixturePlacementMethod == 1</Visible>
		</Parameter>
	</Page>

	<Page>
		<Name>Page8</Name>
		<Text>Style</Text>
		<TextId>1077</TextId>

		<Parameter>
			<Name>Layer</Name>
			<Text>Layer</Text>
			<TextId>1078</TextId>
			<Value>-1</Value>
			<ValueType>Layer</ValueType>
		</Parameter>
		<Parameter>
			<Name>Pen</Name>
			<Text>Pen</Text>
			<TextId>1079</TextId>
			<Value>-1</Value>
			<ValueType>Pen</ValueType>
		</Parameter>
		<Parameter>
			<Name>PenByLayer</Name>
			<Text>Pen by layer</Text>
			<TextId>1080</TextId>
			<Value>True</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>
		<Parameter>
			<Name>Stroke</Name>
			<Text>Linetype</Text>
			<TextId>1081</TextId>
			<Value>-1</Value>
			<ValueType>Stroke</ValueType>
		</Parameter>
		<Parameter>
			<Name>StrokeByLayer</Name>
			<Text>Linetype by layer</Text>
			<TextId>1082</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>
		<Parameter>
			<Name>Color</Name>
			<Text>Color</Text>
			<TextId>1083</TextId>
			<Value>-1</Value>
			<ValueType>Color</ValueType>
		</Parameter>
		<Parameter>
			<Name>ColorByLayer</Name>
			<Text>Color by layer</Text>
			<TextId>1084</TextId>
			<Value>True</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>
		<Parameter>
			<Name>UseGlobalProperties</Name>
			<Text>Use global settings for pen, linetype, color</Text>
			<TextId>1085</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>
	</Page>


</Element>