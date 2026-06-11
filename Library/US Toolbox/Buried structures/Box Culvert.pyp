<?xml version="1.0" encoding="utf-8"?>
<Element>
	<Script>
		<Name>AllbauParts\BoxCulvertLinked.py</Name>
		<Title>Box Culvert</Title>
		<TextId>1000</TextId>
		<Version>1.0.13.0</Version>
		<ReadLastInput>True</ReadLastInput>
	</Script>

	<Page>
		<Name>Page1</Name>
		<Text>Box Culvert</Text>
		<TextId>1000</TextId>
		
		<Parameter>
			<Name>Expander85</Name>
			<Text>Support</Text>
			<TextId>1001</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>Row1</Name>
				<Text>First time user?</Text>
				<TextId>1002</TextId>
				<ValueType>Row</ValueType>
				<Parameter>
					<Name>Button1</Name>
					<Text>Tutorial video</Text>
					<TextId>1003</TextId>
					<EventId>4000</EventId>
					<ValueType>Button</ValueType>
				</Parameter>
				<Visible>True</Visible>
			</Parameter>

			<Parameter>
				<Name>Row2</Name>
				<Text>Got some ideas?</Text>
				<TextId>1004</TextId>
				<ValueType>Row</ValueType>
				<Parameter>
					<Name>Button2</Name>
					<Text>Suggestion box</Text>
					<TextId>1005</TextId>
					<EventId>5000</EventId>
					<ValueType>Button</ValueType>
				</Parameter>
			</Parameter>
		</Parameter>

		<Parameter>
			<Name>Separator85</Name>
			<ValueType>Separator</ValueType>
		</Parameter>
		
		<Parameter>
			<Name>Expander1</Name>
			<Text>Eriksson Culvert link</Text>
			<TextId>1006</TextId>
			<ValueType>Expander</ValueType>
			<Visible>False</Visible>

			<Parameter>
				<Name>FileName</Name>
				<Text>File</Text>
				<TextId>1007</TextId>
				<Value>Select file</Value>
				<ValueType>String</ValueType>
				<Enable>False</Enable>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text> </Text>
				<TextId>1008</TextId>
				<ValueType>Row</ValueType>

				<Parameter>
					<Name>Button1</Name>
					<Text>Update</Text>
					<TextId>1009</TextId>
					<EventId>1000</EventId>
					<ValueType>Button</ValueType>
				</Parameter>

				<Parameter>
					<Name>Button2</Name>
					<Text>Save</Text>
					<TextId>1010</TextId>
					<EventId>2000</EventId>
					<ValueType>Button</ValueType>
				</Parameter>

				<Parameter>
					<Name>Button3</Name>
					<Text>Select...</Text>
					<TextId>1011</TextId>
					<EventId>3000</EventId>
					<ValueType>Button</ValueType>
				</Parameter>
			</Parameter>

		</Parameter>
		<Parameter>
			<Name>SpecialValuesExpander</Name>
			<Text>Special values</Text>
			<TextId>1012</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
			<Parameter>
				<Name>Row0</Name>
				<Text>Volume</Text>
				<TextId>1013</TextId>
				<ValueType>Row</ValueType>     
				<Parameter>
					<Name>Volume</Name>
					<Text>Volume</Text>
					<TextId>1013</TextId>
					<Value>0.450</Value>
					<Enable>False</Enable>
					<ValueType>Double</ValueType>
				</Parameter>
				<Parameter>
					<Name>VolumeUnit</Name>
					<Value>ft³</Value>
					<Text>ft³</Text>              
					<TextId>1014</TextId>
					<ValueType>Text</ValueType>
				</Parameter>
			</Parameter>
			<Parameter>
				<Name>Row1</Name>
				<Text>Surface</Text>
				<TextId>1015</TextId>
				<ValueType>Row</ValueType>     
				<Parameter>
					<Name>Surface</Name>
					<Text>Surface</Text>
					<TextId>1015</TextId>
					<Value>5.1</Value>
					<Enable>False</Enable>
					<ValueType>Double</ValueType>
				</Parameter>
				<Parameter>
					<Name>SurfaceUnit</Name>
					<Value>ft²</Value>
					<Text>ft²</Text>              
					<TextId>1016</TextId>
					<ValueType>Text</ValueType>
				</Parameter>
			</Parameter>  
			<Parameter>
				<Name>Row2</Name>
				<Text>Density</Text>
				<TextId>1017</TextId>
				<ValueType>Row</ValueType>     
				<Parameter>
					<Name>Density</Name>
					<Text>Density</Text>
					<TextId>1017</TextId>
					<Value>2500</Value>
					<ValueType>Double</ValueType>
				</Parameter>
				<Parameter>
					<Name>DensityUnit</Name>
					<Value>lb/ft³</Value>
					<Text>lb/ft³</Text>              
					<TextId>1018</TextId>
					<ValueType>Text</ValueType>
				</Parameter>
			</Parameter>   
			<Parameter>
				<Name>Row3</Name>
				<Text>Weight</Text>
				<TextId>1019</TextId>
				<ValueType>Row</ValueType>
				<Parameter>
					<Name>Weight</Name>
					<Text>Weight</Text>
					<TextId>1019</TextId>
					<Value>1125</Value>
					<Enable>False</Enable>
					<ValueType>Double</ValueType>
				</Parameter>
				<Parameter>
					<Name>WeightUnit</Name>
					<Value>lb</Value>
					<Text>lb</Text>              
					<TextId>1020</TextId>
					<ValueType>Text</ValueType>
				</Parameter>
			</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander1</Name>
			<Text>Geometry</Text>
			<TextId>1021</TextId>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>CreatePythonPart</Name>
				<Text>Create PythonPart</Text>
				<TextId>1022</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>

			<Parameter>
				<Name>CreateView</Name>
				<Text>Create views</Text>
				<TextId>1023</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
    		</Parameter>
			
			<Parameter>
				<Name>Span</Name>
				<Text>Clear span</Text>
				<TextId>1024</TextId>
				<Value>4876.8</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>

			<Parameter>
				<Name>Height</Name>
				<Text>Clear height</Text>
				<TextId>1025</TextId>
				<Value>2438.4</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>

			<Parameter>
				<Name>Length</Name>
				<Text>Segment length</Text>
				<TextId>1026</TextId>
				<Value>2438.4</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>

			<Parameter>
				<Name>Skew</Name>
				<Text>Skew angle</Text>
				<TextId>1027</TextId>
				<Value>0</Value>
				<ValueType>Angle</ValueType>
			</Parameter>

			<Parameter>
				<Name>Separator1</Name>
				<ValueType>Separator</ValueType>
			</Parameter>

			<Parameter>
				<Name>TopSlab</Name>
				<Text>Top slab thickness</Text>
				<TextId>1028</TextId>
				<Value>304.8</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>BottomSlab</Name>
				<Text>Bottom slab thickness</Text>
				<TextId>1029</TextId>
				<Value>304.8</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>Wall</Name>
				<Text>Wall thickness</Text>
				<TextId>1030</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>Haunch</Name>
				<Text>Haunch thickness</Text>
				<TextId>1031</TextId>
				<Value>203.2</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>Separator1</Name>
				<ValueType>Separator</ValueType>
			</Parameter>

			<Parameter>
				<Name>BellChecked</Name>
				<Text>Bell</Text>
				<TextId>1032</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>SpigotChecked</Name>
				<Text>Spigot</Text>
				<TextId>1033</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>

			<Parameter>
				<Name>JointWidth</Name>
				<Text>Joint width</Text>
				<TextId>1034</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<Visible>BellChecked or SpigotChecked</Visible>
			</Parameter>
			<Parameter>
				<Name>JointDepth</Name>
				<Text>Joint depth</Text>
				<TextId>1035</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<Visible>BellChecked or SpigotChecked</Visible>
			</Parameter>
			<Parameter>
				<Name>JointSlope</Name>
				<Text>Slope</Text>
				<TextId>1036</TextId>
				<Value>50.8</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<Visible>BellChecked or SpigotChecked</Visible>
			</Parameter>

			<Parameter>
				<Name>Separator1</Name>
				<ValueType>Separator</ValueType>
			</Parameter>

			<Parameter>
				<Name>HeadwallChecked</Name>
				<Text>Headwall</Text>
				<TextId>1037</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>HeadwallWidth</Name>
				<Text>Headwall width</Text>
				<TextId>1038</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<Visible>HeadwallChecked</Visible>
			</Parameter>
			<Parameter>
				<Name>HeadwallDepth</Name>
				<Text>Headwall height</Text>
				<TextId>1039</TextId>
				<Value>101.6</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
				<Visible>HeadwallChecked</Visible>
			</Parameter>

		</Parameter>

	</Page>

	<Page>
		<Name>Page1</Name>
		<Text>Reinforcement</Text>
		<TextId>1040</TextId>
		<Parameter>
			<Name>IncludeReinf</Name>
			<Text>Include reinforcement</Text>
			<TextId>1041</TextId>
			<Value>True</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>
		
		<Parameter>
			<Name>Expander2</Name>
			<Text>General</Text>
			<TextId>1042</TextId>
			<ValueType>Expander</ValueType>
			<Visible>IncludeReinf</Visible>

			<Parameter>
				<Name>ReinfMesh</Name>
				<Text>Use mesh</Text>
				<TextId>1043</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
			    <Name>CastInPlaceZone</Name>
				<Text>Сast-in-place zone</Text>
				<TextId>1044</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				 <Name>CastInPlaceLength</Name>
            	 <Text>Zone length</Text>
            	 <TextId>1045</TextId>
            	 <Value>0</Value>
				 <Enable>CastInPlaceZone == True</Enable>
            	 <ValueType>Length</ValueType>
			</Parameter>
			<Parameter>
				<Name>ConcreteGrade</Name>
				<Text>Concrete grade</Text>
				<TextId>1046</TextId>
				<Value>4</Value>
				<ValueType>ReinfConcreteGrade</ValueType>
			</Parameter>
			
			<Parameter>
				<Name>Diameter</Name>
				<Text>Sheet diameter</Text>
				<TextId>1048</TextId>
				<Value>10.0</Value>
				<ValueType>ReinfBarDiameter</ValueType>
				<Visible>False</Visible>
			</Parameter>
			<Parameter>
				<Name>ExteriorConcreteCover</Name>
				<Text>Exterior concrete cover</Text>
				<TextId>1049</TextId>
				<Value>50.8</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>InteriorConcreteCover</Name>
				<Text>Interior concrete cover</Text>
				<TextId>1050</TextId>
				<Value>50.8</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>TopSlabExteriorConcreteCover</Name>
				<Text>Top slab exterior concrete cover</Text>
				<TextId>1051</TextId>
				<Value>50.8</Value>
				<ValueType>Length</ValueType>
				<MinValue>0</MinValue>
			</Parameter>
			<Parameter>
				<Name>Distance</Name>
				<Text>Sheet spacing</Text>
				<TextId>1052</TextId>
				<Value>152.4</Value>
				<ValueType>Length</ValueType>
				<MinValue>2 * Diameter</MinValue>
				<Visible>False</Visible>
			</Parameter>
			<Parameter>
				<Name>BendingRoller</Name>
				<Text>Bending roller</Text>
				<TextId>1053</TextId>
				<Value>4.0</Value>
				<ValueType>ReinfBendingRoller</ValueType>
				<Visible>False</Visible>
			</Parameter>

		</Parameter>

		<Parameter>
			<Name>Expander4</Name>
			<Text>Sheet configuration</Text>
			<TextId>1054</TextId>
			<ValueType>Expander</ValueType>
			<!-- <Visible>IncludeReinf == True and ReinfMesh == True</Visible> -->
			<Parameter>
				<Name>ExteriorConfigRadioGroup</Name>
				<Text>Exterior configuration</Text>
				<TextId>1055</TextId>
				<Value>0</Value>
				<ValueType>RadioButtonGroup</ValueType>
				<Visible>IncludeReinf == True and ReinfMesh == True</Visible>
				<Parameter>
					<Name>ExtTwoRadioButton</Name>
					<Text>Exterior 2-sheet</Text>
					<TextId>1056</TextId>
					<Value>0</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
				<Parameter>
					<Name>ExtFourRadioButton</Name>
					<Text>Exterior 4-sheet</Text>
					<TextId>1057</TextId>
					<Value>1</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
				<Parameter>
					<Name>ExtEightRadioButton</Name>
					<Text>Exterior 8-sheet</Text>
					<TextId>1058</TextId>
					<Value>2</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
			
			<Parameter>
				<Name>InteriorConfigRadioGroup</Name>
				<Text>Interior configuration</Text>
				<TextId>1059</TextId>
				<Value>1</Value>
				<ValueType>RadioButtonGroup</ValueType>
				<Visible>IncludeReinf == True and ReinfMesh == True</Visible>
				<Parameter>
					<Name>IntTwoRadioButton</Name>
					<Text>Interior 2-sheet</Text>
					<TextId>1060</TextId>
					<Value>0</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
				<Parameter>
					<Name>IntFourRadioButton</Name>
					<Text>Interior 4-sheet</Text>
					<TextId>1061</TextId>
					<Value>1</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
			</Parameter>
        </Parameter>

		

		<Parameter>
			<Name>Expander3</Name>
			<Text>Reinforcement</Text>
			<TextId>1062</TextId>
			<ValueType>Expander</ValueType>
			<Visible>ReinfMesh == True and IncludeReinf == True</Visible>

			<Parameter>
				<Name>MainMeshGroup</Name>
				<Text>Mesh Group</Text>
				<TextId>1063</TextId>
				<Value>-1</Value>
				<ImperialValue>-1</ImperialValue>
				<ValueType>ReinfMeshGroup</ValueType>
				<Visible>ReinfMesh == True</Visible>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Top slab interior - A100</Text>
				<TextId>1064</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == True and InteriorConfigRadioGroup==1</Visible>
				<Parameter>
					<Name>TopSlabIntMeshType</Name>
					<Text>Mesh Type</Text>
					<TextId>1065</TextId>
					<Value>-1</Value>
					<ImperialValue>-1</ImperialValue>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinfMesh == True</Visible>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Bottom slab interior - A200</Text>
				<TextId>1066</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == True</Visible>
				<Parameter>
					<Name>BotSlabIntMeshType</Name>
					<Text>Mesh Type</Text>
					<TextId>1065</TextId>
					<Value>-1</Value>
					<ImperialValue>-1</ImperialValue>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinfMesh == True and InteriorConfigRadioGroup==1</Visible>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Top slab exterior – A300</Text>
				<TextId>1067</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == True</Visible>
				<Parameter>
					<Name>TopSlabExtMeshType</Name>
					<Text>Mesh Type</Text>
					<TextId>1065</TextId>
					<Value>-1</Value>
					<ImperialValue>-1</ImperialValue>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinfMesh == True and (ExteriorConfigRadioGroup==1 or ExteriorConfigRadioGroup==2)</Visible>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Bottom slab exterior – A400</Text>
				<TextId>1068</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == True</Visible>
				<Parameter>
					<Name>BotSlabExtMeshType</Name>
					<Text>Mesh Type</Text>
					<TextId>1065</TextId>
					<Value>-1</Value>
					<ImperialValue>-1</ImperialValue>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinfMesh == True and (ExteriorConfigRadioGroup==1 or ExteriorConfigRadioGroup==2)</Visible>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Corner/Exterior wall – A1, A2, B2</Text>
				<TextId>1075</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == True and ExteriorConfigRadioGroup==1</Visible>
				<Parameter>
					<Name>SlabWallSlab4ExtMeshType</Name>
					<Text>Mesh Type</Text>
					<TextId>1065</TextId>
					<Value>-1</Value>
					<ImperialValue>-1</ImperialValue>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinfMesh == True</Visible>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Exterior reinforcement – A1, A2, B2, A300, A400</Text>
				<TextId>1076</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == True and ExteriorConfigRadioGroup==0</Visible>
				<Parameter>
					<Name>SlabWallSlab2ExtMeshType</Name>
					<Text>Mesh Type</Text>
					<TextId>1065</TextId>
					<Value>-1</Value>
					<ImperialValue>-1</ImperialValue>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinfMesh == True</Visible>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Top corner - A1</Text>
				<TextId>1077</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == True and ExteriorConfigRadioGroup==2</Visible>
				<Parameter>
					<Name>TopCornerExtMeshType</Name>
					<Text>Mesh Type</Text>
					<TextId>1065</TextId>
					<Value>-1</Value>
					<ImperialValue>-1</ImperialValue>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinfMesh == True</Visible>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Bottom corner - A2</Text>
				<TextId>1078</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == True and ExteriorConfigRadioGroup==2</Visible>
				<Parameter>
					<Name>BotCornerExtMeshType</Name>
					<Text>Mesh Type</Text>
					<TextId>1065</TextId>
					<Value>-1</Value>
					<ImperialValue>-1</ImperialValue>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinfMesh == True</Visible>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Wall interior – B1</Text>
				<TextId>1079</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == True and InteriorConfigRadioGroup==1</Visible>
				<Parameter>
					<Name>WallIntMeshType</Name>
					<Text>Mesh Type</Text>
					<TextId>1065</TextId>
					<Value>-1</Value>
					<ImperialValue>-1</ImperialValue>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinfMesh == True</Visible>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Wall exterior - B2</Text>
				<TextId>1080</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == True and ExteriorConfigRadioGroup==2</Visible>
				<Parameter>
					<Name>WallExtMeshType</Name>
					<Text>Mesh Type</Text>
					<TextId>1065</TextId>
					<Value>-1</Value>
					<ImperialValue>-1</ImperialValue>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinfMesh == True</Visible>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Top Interior reinforcement – A100, B1</Text>
				<TextId>1081</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == True and InteriorConfigRadioGroup==0</Visible>
				<Parameter>
					<Name>WallTopIntMeshType</Name>
					<Text>Mesh Type</Text>
					<TextId>1065</TextId>
					<Value>-1</Value>
					<ImperialValue>-1</ImperialValue>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinfMesh == True</Visible>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Bottom Interior reinforcement – A200, B1</Text>
				<TextId>1082</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == True and InteriorConfigRadioGroup==0</Visible>
				<Parameter>
					<Name>WallBotIntMeshType</Name>
					<Text>Mesh Type</Text>
					<TextId>1065</TextId>
					<Value>-1</Value>
					<ImperialValue>-1</ImperialValue>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinfMesh == True</Visible>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>ExtTwoLapLengthMeshes</Name>
				<Text>Exterior lap length</Text>
				<TextId>1086</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == True and ExteriorConfigRadioGroup==0)</Visible>
			</Parameter>

			<Parameter>
				 <Name>HookLengthMeshes</Name>
            	 <Text>Exterior hook length</Text>
            	 <TextId>1087</TextId>
            	 <Value>609.6</Value>
				 <MinValue>0</MinValue>
            	 <ValueType>Length</ValueType>
				 <ImperialValue>2'</ImperialValue>
				 <Visible>(ReinfMesh == True and ExteriorConfigRadioGroup==1)</Visible>
			</Parameter>

			<Parameter>
				<Name>ExtEightA1VerticalLapLengthMeshes</Name>
				<Text>Vertical leg at top - A1</Text>
				<TextId>1088</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == True and ExteriorConfigRadioGroup==2)</Visible>
			</Parameter>

			<Parameter>
				<Name>ExtEightA2VerticalLapLengthMeshes</Name>
				<Text>Vertical leg at bottom - A2</Text>
				<TextId>1089</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == True and ExteriorConfigRadioGroup==2)</Visible>
			</Parameter>

			<Parameter>
				<Name>ExtEightA1HorizontalLapLengthMeshes</Name>
				<Text>Horizontal leg at top – A1</Text>
				<TextId>1090</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == True and ExteriorConfigRadioGroup==2)</Visible>
			</Parameter>

			<Parameter>
				<Name>ExtEightA2HorizontalLapLengthMeshes</Name>
				<Text>Horizontal leg at bottom – A2</Text>
				<TextId>1091</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == True and ExteriorConfigRadioGroup==2)</Visible>
			</Parameter>

			<Parameter>
				<Name>IntTwoLapLengthMeshes</Name>
				<Text>Interior bar overlap</Text>
				<TextId>1092</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == True and InteriorConfigRadioGroup==0)</Visible>
			</Parameter>
			<Parameter>
				<Name>IntFourLapLengthMeshes</Name>
				<Text>Interior bar overlap</Text>
				<TextId>1092</TextId>
				<Value>50.8</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == True and InteriorConfigRadioGroup==1)</Visible>
			</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander5</Name>
			<Text>Bar configuration</Text>
			<TextId>1200</TextId>
			<ValueType>Expander</ValueType>
			<Visible>IncludeReinf == True and ReinfMesh == False</Visible>
			<Parameter>
				<Name>ExteriorConfigRadioGroupBar</Name>
				<Text>Exterior configuration</Text>
				<TextId>1201</TextId>
				<Value>0</Value>
				<ValueType>RadioButtonGroup</ValueType>
				<Parameter>
					<Name>ExtTwoRadioButtonBar</Name>
					<Text>Exterior 2-bar</Text>
					<TextId>1202</TextId>
					<Value>0</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
				<Parameter>
					<Name>ExtFourRadioButtonBar</Name>
					<Text>Exterior 4-bar</Text>
					<TextId>1203</TextId>
					<Value>1</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
				<Parameter>
					<Name>ExtEightRadioButtonBar</Name>
					<Text>Exterior 8-bar</Text>
					<TextId>1204</TextId>
					<Value>2</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
			</Parameter>
			<Parameter>
				<Name>InteriorConfigRadioGroupBar</Name>
				<Text>Interior configuration</Text>
				<TextId>1205</TextId>
				<Value>1</Value>
				<ValueType>RadioButtonGroup</ValueType>
				<Parameter>
					<Name>IntTwoRadioButtonBar</Name>
					<Text>Interior 2-bar</Text>
					<TextId>1206</TextId>
					<Value>0</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
				<Parameter>
					<Name>IntFourRadioButtonBar</Name>
					<Text>Interior 4-bar</Text>
					<TextId>1207</TextId>
					<Value>1</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
			</Parameter>
        </Parameter>

		<Parameter>
			<Name>Expander3</Name>
			<Text>Reinforcement</Text>
			<TextId>1071</TextId>
			<ValueType>Expander</ValueType>
			<Visible>ReinfMesh == False and IncludeReinf == True</Visible>
			<Parameter>
				<Name>RowCoordinates</Name>
				<Text> </Text>
				<TextId>1008</TextId>
				<ValueType>Row</ValueType>
				<Parameter>
					<Name>Sheet diameter</Name>
					<Value>Bar diameter</Value>
					<ValueType>Text</ValueType>
				</Parameter>
				<Parameter>
					<Name>Sheet spacing</Name>
					<Value>Bar spacing</Value>
					<ValueType>Text</ValueType>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Top slab interior - A100</Text>
				<TextId>1064</TextId>
				<ValueType>Row</ValueType>
				<Visible>(ReinfMesh == False and InteriorConfigRadioGroupBar==1)</Visible>

				<Parameter>
					<Name>A100Size</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>
				<Parameter>
					<Name>A100Spacing</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Bottom slab interrior - A200</Text>
				<TextId>1072</TextId>
				<ValueType>Row</ValueType>
				<Visible>(ReinfMesh == False and InteriorConfigRadioGroupBar==1)</Visible>

				<Parameter>
					<Name>A200Size</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>

				<Parameter>
					<Name>A200Spacing</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Top slab exterior - A300</Text>
				<TextId>1073</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == False and (ExteriorConfigRadioGroupBar==1 or ExteriorConfigRadioGroupBar==2)</Visible>

				<Parameter>
					<Name>A300Size</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>

				<Parameter>
					<Name>A300Spacing</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Bottom slab exterior - A400</Text>
				<TextId>1074</TextId>
				<ValueType>Row</ValueType>
				<Visible>ReinfMesh == False and (ExteriorConfigRadioGroupBar==1 or ExteriorConfigRadioGroupBar==2)</Visible>
				<Parameter>
					<Name>A400Size</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>

				<Parameter>
					<Name>A400Spacing</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Corner/Exterior wall – A1, A2, B2</Text>
				<TextId>1075</TextId>
				<ValueType>Row</ValueType>
				<Visible>(ReinfMesh == False and ExteriorConfigRadioGroupBar==1)</Visible>
				<Parameter>
					<Name>A1Size</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>

				<Parameter>
					<Name>A1Spacing</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>
			
			<Parameter>
				<Name>Row1</Name>
				<Text>Exterior reinforcement – A1, A2, B2, A300, A400</Text>
				<TextId>1076</TextId>
				<ValueType>Row</ValueType>
				<Visible>(ReinfMesh == False and ExteriorConfigRadioGroupBar==0)</Visible>
				<Parameter>
					<Name>A1SizeTwoExt</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>
				<Parameter>
					<Name>A1SpacingTwoExt</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>
	
			<Parameter>
				<Name>Row1</Name>
				<Text>Top corner - A1</Text>
				<TextId>1077</TextId>
				<ValueType>Row</ValueType>
				<Visible>(ReinfMesh == False and ExteriorConfigRadioGroupBar==2)</Visible>
				<Parameter>
					<Name>A1SizeEightExt</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>
				<Parameter>
					<Name>A1SpacingEightExt</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Bottom corner - A2</Text>
				<TextId>1078</TextId>
				<ValueType>Row</ValueType>
				<Visible>(ReinfMesh == False and  ExteriorConfigRadioGroupBar==2)</Visible>
				<Parameter>
					<Name>A2SizeEightExt</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>
				<Parameter>
					<Name>A2SpacingEightExt</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Wall interior – B1</Text>
				<TextId>1079</TextId>
				<ValueType>Row</ValueType>
				<Visible>(ReinfMesh == False and InteriorConfigRadioGroupBar==1)</Visible>			
				<Parameter>
					<Name>B1Size</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>
				<Parameter>
					<Name>B1Spacing</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Wall exterior - B2</Text>
				<TextId>1080</TextId>
				<ValueType>Row</ValueType>
				<Visible>(ReinfMesh == False and ExteriorConfigRadioGroupBar==2)</Visible>	
				<Parameter>
					<Name>B2SizeEightExt</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>
				<Parameter>
					<Name>B2SpacingEightExt</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Top Interior reinforcement – A100, B1</Text>
				<TextId>1081</TextId>
				<ValueType>Row</ValueType>
				<Visible>(ReinfMesh == False and InteriorConfigRadioGroupBar==0)</Visible>
				<Parameter>
					<Name>A100SizeTwoInt</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>
				<Parameter>
					<Name>A100SpacingTwoInt</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>
			
			<Parameter>
				<Name>Row1</Name>
				<Text>Bottom Interior reinforcement – A200, B1</Text>
				<TextId>1082</TextId>
				<ValueType>Row</ValueType>
				<Visible>(ReinfMesh == False and InteriorConfigRadioGroupBar==0)</Visible>
				<Parameter>
					<Name>A200SizeTwoInt</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>
				<Parameter>
					<Name>A200SpacingTwoInt</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Longitudinal exterior - C1</Text>
				<TextId>1083</TextId>
				<ValueType>Row</ValueType>
				<Visible>(ReinfMesh == False)</Visible>
				<Parameter>
					<Name>C1Size</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>
				<Parameter>
					<Name>C1Spacing</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Top slab longitudinal interior - C100</Text>
				<TextId>1084</TextId>
				<ValueType>Row</ValueType>
				<Visible>(ReinfMesh == False)</Visible>

				<Parameter>
					<Name>C100Size</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>

				<Parameter>
					<Name>C100Spacing</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text>Bottom slab longitudinal interior - C200</Text>
				<TextId>1085</TextId>
				<ValueType>Row</ValueType>
				<Visible>(ReinfMesh == False)</Visible>

				<Parameter>
					<Name>C200Size</Name>
					<Text>Sheet diameter</Text>
					<TextId>1048</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
				</Parameter>

				<Parameter>
					<Name>C200Spacing</Name>
					<Text>Sheet spacing</Text>
					<TextId>1052</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<MinValue>2 * Diameter</MinValue>
				</Parameter>
			</Parameter>
			<Parameter>
				<Name>SteelGrade</Name>
				<Text>Steel grade</Text>
				<TextId>1047</TextId>
				<Value>4</Value>
				<Visible>ReinfMesh==False</Visible>
				<ValueType>ReinfSteelGrade</ValueType>
			</Parameter>
			<Parameter>
				<Name>ExtTwoLapLength</Name>
				<Text>Exterior lap length</Text>
				<TextId>1086</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == False and ExteriorConfigRadioGroupBar==0)</Visible>
			</Parameter>

			<Parameter>
				 <Name>HookLength</Name>
            	 <Text>Exterior hook length</Text>
            	 <TextId>1087</TextId>
            	 <Value>609.6</Value>
				 <MinValue>0</MinValue>
            	 <ValueType>Length</ValueType>
				 <ImperialValue>2'</ImperialValue>
				 <Visible>(ReinfMesh == False and ExteriorConfigRadioGroupBar==1)</Visible>
			</Parameter>

			<Parameter>
				<Name>ExtEightA1VerticalLapLength</Name>
				<Text>Vertical leg at top - A1</Text>
				<TextId>1088</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == False and ExteriorConfigRadioGroupBar==2)</Visible>
			</Parameter>

			<Parameter>
				<Name>ExtEightA2VerticalLapLength</Name>
				<Text>Vertical leg at bottom - A2</Text>
				<TextId>1089</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == False and ExteriorConfigRadioGroupBar==2)</Visible>
			</Parameter>

			<Parameter>
				<Name>ExtEightA1HorizontalLapLength</Name>
				<Text>Horizontal leg at top – A1</Text>
				<TextId>1090</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == False and ExteriorConfigRadioGroupBar==2)</Visible>
			</Parameter>

			<Parameter>
				<Name>ExtEightA2HorizontalLapLength</Name>
				<Text>Horizontal leg at bottom – A2</Text>
				<TextId>1091</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == False and ExteriorConfigRadioGroupBar==2)</Visible>
			</Parameter>

			<Parameter>
				<Name>IntTwoLapLength</Name>
				<Text>Interior bar overlap</Text>
				<TextId>1092</TextId>
				<Value>609.6</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == False and InteriorConfigRadioGroupBar==0)</Visible>
			</Parameter>
			<Parameter>
				<Name>IntFourLapLength</Name>
				<Text>Interior bar overlap</Text>
				<TextId>1092</TextId>
				<Value>50.8</Value>
				<ValueType>Length</ValueType>
				<Visible>(ReinfMesh == False and InteriorConfigRadioGroupBar==1)</Visible>
			</Parameter>

		</Parameter>

		</Parameter>
	</Page>

</Element>
