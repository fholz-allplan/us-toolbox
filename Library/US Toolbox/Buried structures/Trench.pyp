<?xml version="1.0" encoding="utf-8"?>
<Element>
	<Script>
		<Name>AllbauParts\PrecastTrench.py</Name>
		<Title>Trench</Title>
		<TextId>1000</TextId>
		<Version>1.0.2.3</Version>
		<ReadLastInput>True</ReadLastInput>
		<Interactor>True</Interactor>
	</Script>
	<Page>
		<Name>Page1</Name>
		<Text>Placement</Text>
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
			<Name>CreatePythonPart</Name>
			<Text>Create PythonPart</Text>
			<TextId>1007</TextId>
			<Value>True</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>

		<Parameter>
			<Name>Expander1</Name>
			<Text>Placement line</Text>
			<TextId>1008</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
			<Parameter>
				<Name>EnterPath</Name>
				<Text>Points</Text>
				<TextId>1009</TextId>
				<ValueType>Row</ValueType>

				<Parameter>
					<Name>EnterPath</Name>
					<Text>Enter</Text>
					<TextId>1010</TextId>
					<EventId>2001</EventId>
					<ValueType>Button</ValueType>
				</Parameter>
				<Parameter>
					<Name>SelectPath</Name>
					<Text>Select</Text>
					<TextId>1011</TextId>
					<EventId>2002</EventId>
					<ValueType>Button</ValueType>
				</Parameter>
			</Parameter>
			<Parameter>
				<Name>Polyline3D</Name>
				<Text> </Text>
				<TextId>1012</TextId>
				<Value/>
				<ValueType>Polyline3D</ValueType>
			</Parameter>
			<Parameter>
				<Name>SavePolyline3D</Name>
				<Text>Save placement line</Text>
				<TextId>1013</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander2</Name>
			<Text>Cross-section</Text>
			<TextId>1014</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
			<Parameter>
				<Name>CoordCount</Name>
				<Text>Number of coordinates</Text>
				<TextId>1015</TextId>
				<TextId>1007</TextId>
				<Value>13</Value>
				<MinValue>1</MinValue>
				<MaxValue>100</MaxValue>
				<ValueType>Integer</ValueType>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text> </Text>
				<TextId>1012</TextId>
				<ValueType>Row</ValueType>

				<Parameter>
					<Name>X</Name>
					<Value>X</Value>
					<ValueType>Text</ValueType>
				</Parameter>
				<Parameter>
					<Name>YStart</Name>
					<Value>Y start</Value>
					<ValueType>Text</ValueType>
				</Parameter>
				<Parameter>
					<Name>Variable</Name>
					<Value>Variable</Value>
					<ValueType>Text</ValueType>
				</Parameter>
				<Parameter>
					<Name>YEnd</Name>
					<Value>Y end</Value>
					<ValueType>Text</ValueType>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>CrossSectionData</Name>
				<Text>Cross section</Text>
				<TextId>1016</TextId>
				<Value>[(10|10|False|0)] * 13</Value>
				<ValueType>tuple(Length,Length,CheckBox,Length)</ValueType>
				<Dimensions>CoordCount</Dimensions>
			</Parameter>

			<Parameter>
				<Name>Row1</Name>
				<Text> </Text>
				<TextId>1012</TextId>
				<ValueType>Row</ValueType>
				<Parameter>
					<Name>DefaultConfig</Name>
					<Text>Default values</Text>
					<TextId>1017</TextId>
					<EventId>2003</EventId>
					<ValueType>Button</ValueType>
				</Parameter>
				<Parameter>
					<Name>RefreshPalette</Name>
					<Text>Refresh palette</Text>
					<TextId>1018</TextId>
					<EventId>2004</EventId>
					<ValueType>Button</ValueType>
				</Parameter>
			</Parameter>
		</Parameter>
	</Page>
</Element>