<?xml version="1.0" encoding="utf-8"?>
<Element>
    <Script>
        <Name>AllbauParts\PrecastVault\PrecastVault.py</Name>
        <Version>1.0.37.1</Version>
        <Text>Vault v2</Text>
        <Title>Vault v2</Title>
        <TextId>1000</TextId>
        <ReadLastInput>True</ReadLastInput>
    </Script>

	<!-- Geometry Page -->
    <Page>
        <Name>PageGeometry</Name>
        <Text>Geometry</Text>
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

		<!-- Creation method -->
		<Parameter>
            <Name>RadioGroupCreateAs</Name>
            <Text>Create as</Text>
            <TextId>1007</TextId>
            <Value>1</Value>
            <ValueType>RadioButtonGroup</ValueType>

            <Parameter>
                <Name>RadioButton01</Name>
                <Text>3D elements</Text>
                <TextId>1008</TextId>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
            </Parameter>

            <Parameter>
                <Name>RadioButton02</Name>
                <Text>PythonPart</Text>
                <TextId>1009</TextId>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
            </Parameter>
		</Parameter>

		<!-- Inner Dimensions -->
		<Parameter>
			<Name>Expander00</Name>
			<Text>Inner dimensions</Text>
			<TextId>1010</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
				<Parameter>
					<Name>HeightInputMode</Name>
					<Text>Height input</Text>
					<TextId>3000</TextId>
					<Value>Simple height split</Value>
					<ValueType>StringComboBox</ValueType>
					<ValueList>Simple height split|Elevations</ValueList>
				</Parameter>
				<Parameter>
					<Name>TopElevation</Name>
					<Text>Top elevation</Text>
					<TextId>3001</TextId>
					<Value>3048</Value>
					<ValueType>Length</ValueType>
					<ImperialValue>10'</ImperialValue>
					<MinValue>-1000000000</MinValue>
					<MaxValue>1000000000</MaxValue>
					<Visible>HeightInputMode == 'Elevations'</Visible>
				</Parameter>
				<Parameter>
					<Name>BottomElevMode</Name>
					<Text>Bottom defined by</Text>
					<TextId>3002</TextId>
					<Value>Distance below lowest invert</Value>
					<ValueType>StringComboBox</ValueType>
					<ValueList>Bottom elevation|Distance below lowest invert</ValueList>
					<Visible>HeightInputMode == 'Elevations'</Visible>
				</Parameter>
				<Parameter>
					<Name>BottomElevation</Name>
					<Text>Bottom elevation (top of bottom slab)</Text>
					<TextId>3003</TextId>
					<Value>0</Value>
					<ValueType>Length</ValueType>
					<MinValue>-1000000000</MinValue>
					<MaxValue>1000000000</MaxValue>
					<Visible>HeightInputMode == 'Elevations' and BottomElevMode == 'Bottom elevation'</Visible>
				</Parameter>
				<Parameter>
					<Name>DistBelowInvert</Name>
					<Text>Distance below lowest invert</Text>
					<TextId>3004</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<ImperialValue>6"</ImperialValue>
					<MinValue>0</MinValue>
					<Visible>HeightInputMode == 'Elevations' and BottomElevMode == 'Distance below lowest invert'</Visible>
				</Parameter>
				<Parameter>
					<Name>ComputedBottomElevation</Name>
					<Text>Computed bottom elevation</Text>
					<TextId>3005</TextId>
					<Value>0</Value>
					<ValueType>Length</ValueType>
					<MinValue>-1000000000</MinValue>
					<MaxValue>1000000000</MaxValue>
					<Enable>False</Enable>
					<Visible>HeightInputMode == 'Elevations' and BottomElevMode == 'Distance below lowest invert'</Visible>
				</Parameter>
            <Parameter>
                <Name>HeightSplitRow</Name>
                <Text>Height split</Text>
                <TextId>1011</TextId>
                <ValueType>Row</ValueType>

				<Parameter>
					<Name>HeightSplit</Name>
					<Text>Height split</Text>
					<TextId>1011</TextId>
					<Value>812.8;508</Value>
					<ImperialValue>32";20"</ImperialValue>
					<ValueType>String</ValueType>
				</Parameter>
                <Parameter>
                    <Name>HeightSplitRowPic</Name>
                    <Value>param01.png</Value>
                    <ValueType>Picture</ValueType>
                </Parameter>
            </Parameter>
			<Parameter>
				<Name>Height</Name>
				<Text>Height</Text>
				<TextId>1012</TextId>
				<Value>711.2</Value>
				<MinValue>200</MinValue>
				<ValueType>Length</ValueType>
				<Enable>False</Enable>
			</Parameter>
            <Parameter>
                <Name>WidthRow</Name>
				<Text>Width</Text>
                <TextId>1013</TextId>
                <ValueType>Row</ValueType>

				<Parameter>
					<Name>Width</Name>
					<Text>Width</Text>
					<TextId>1013</TextId>
					<Value>2032</Value>
					<ImperialValue>80"</ImperialValue>
					<MinValue>200</MinValue>
					<!--<MaxValue>Length</MaxValue>-->
					<ValueType>Length</ValueType>
				</Parameter>
                <Parameter>
                    <Name>WidthRowPic</Name>
                    <Value>param02.png</Value>
                    <ValueType>Picture</ValueType>
                </Parameter>
            </Parameter>
            <Parameter>
                <Name>LengthRow</Name>
				<Text>Length</Text>
                <TextId>1014</TextId>
                <ValueType>Row</ValueType>

				<Parameter>
					<Name>Length</Name>
					<Text>Length</Text>
					<TextId>1014</TextId>
					<Value>2997.2</Value>
					<ImperialValue>118"</ImperialValue>
					<MinValue>200</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
                <Parameter>
                    <Name>LengthRowPic</Name>
                    <Value>param03.png</Value>
                    <ValueType>Picture</ValueType>
                </Parameter>
            </Parameter>

			<Parameter>
				<Name>VaultPicture1</Name>
				<Value>VaultSettings1.png</Value>
				<Orientation>Middle</Orientation>
				<ValueType>Picture</ValueType>
			</Parameter>

		</Parameter>

		<!-- Slabs Dimensions -->
		<Parameter>
			<Name>Expander01</Name>
			<Text>Slabs</Text>
			<TextId>1015</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

			<!-- Is top included slab?	-->
			<Parameter>
				<Name>AddTopSlab</Name>
				<Text>Add top slab</Text>
				<TextId>1016</TextId>
				<Value>True</Value>
				<ValueType>Checkbox</ValueType>
				<Enable>not BottomPartSameAsTopCheckbox</Enable>
			</Parameter>
			<!-- Is top same as bottom	-->
			<Parameter>
				<Name>BottomPartSameAsTopCheckbox</Name>
				<Text>Bottom same as top</Text>
				<TextId>1200</TextId>
				<Value>False</Value>
				<ValueType>Checkbox</ValueType>
				<Enable>AddTopSlab</Enable>
			</Parameter>
			<!-- Top slab parameters -->
            <Parameter>
                <Name>ThicknessTopRow</Name>
				<Text>Top thickness</Text>
                <TextId>1017</TextId>
                <ValueType>Row</ValueType>
				<Visible>AddTopSlab</Visible>

				<Parameter>
					<Name>ThicknessTop</Name>
					<Text>Top thickness</Text>
					<TextId>1017</TextId>
					<Value>254</Value>
					<MinValue>50</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
                <Parameter>
                    <Name>ThicknessTopRowPic</Name>
                    <Value>param04.png</Value>
                    <ValueType>Picture</ValueType>
                </Parameter>
            </Parameter>
			<Parameter>
				<Name>DropkeyDepth</Name>
				<Text>Drop key depth</Text>
				<TextId>1018</TextId>
				<Value>25.4</Value>
				<MinValue>0</MinValue>
				<ValueType>Length</ValueType>
				<Visible>AddTopSlab</Visible>
			</Parameter>
			<Parameter>
				<Name>DropkeyWidth</Name>
				<Text>Drop key width</Text>
				<TextId>1019</TextId>
				<Value>25.4</Value>
				<ImperialValue>6"</ImperialValue>
				<MinValue>max(WallThicknessLong, WallThicknessShort)</MinValue>
				<ValueType>Length</ValueType>
				<Visible>AddTopSlab</Visible>
			</Parameter>

			<!-- Bottom slab parameters -->
            <Parameter>
                <Name>ThicknessBottomRow</Name>
				<Text>Bottom thickness</Text>
                <TextId>1020</TextId>
                <ValueType>Row</ValueType>

				<Parameter>
					<Name>ThicknessBottom</Name>
					<Text>Bottom thickness</Text>
					<TextId>1020</TextId>
					<Value>254</Value>
					<MinValue>50</MinValue>
					<ValueType>Length</ValueType>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>
                <Parameter>
                    <Name>ThicknessBottomRowPic</Name>
                    <Value>param05.png</Value>
                    <ValueType>Picture</ValueType>
                </Parameter>
            </Parameter>

			<Parameter>
				<Name>SplitBottom</Name>
				<Text>Split at bottom</Text>
				<TextId>1021</TextId>
				<Value>False</Value>
				<ValueType>Checkbox</ValueType>
				<Enable>not BottomPartSameAsTopCheckbox</Enable>
			</Parameter>
			<Parameter>
				<Name>SplitTop</Name>
				<Text>Split at top</Text>
				<TextId>1201</TextId>
				<Value>False</Value>
				<ValueType>Checkbox</ValueType>
				<Visible>AddTopSlab</Visible>
			</Parameter>

			<Parameter>
				<Name>VaultPicture2</Name>
				<Value>VaultSettings2.png</Value>
				<Orientation>Middle</Orientation>
				<ValueType>Picture</ValueType>
			</Parameter>

		</Parameter>

		<!-- Ledge Dimensions -->
		<Parameter>
			<Name>Expander02</Name>
			<Text>Ledge Length</Text>
			<TextId>1022</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
            <Parameter>
                <Name>LedgeLengthLongRow</Name>
				<Text>Long side</Text>
                <TextId>1023</TextId>
                <ValueType>Row</ValueType>

				<Parameter>
					<Name>LedgeLengthLong</Name>
					<Text>Long side</Text>
					<TextId>1023</TextId>
					<Value>0</Value>
					<ImperialValue>0</ImperialValue>
					<MinValue>0</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
                <Parameter>
                    <Name>LedgeLengthLongRowPic</Name>
                    <Value>param06.png</Value>
                    <ValueType>Picture</ValueType>
                </Parameter>
            </Parameter>
            <Parameter>
                <Name>LedgeLengthShortRow</Name>
				<Text>Short side</Text>
                <TextId>1024</TextId>
                <ValueType>Row</ValueType>

				<Parameter>
					<Name>LedgeLengthShort</Name>
					<Text>Short side</Text>
					<TextId>1024</TextId>
					<Value>0</Value>
					<ImperialValue>0</ImperialValue>
					<MinValue>0</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
                <Parameter>
                    <Name>LedgeLengthShortRowPic</Name>
                    <Value>param07.png</Value>
                    <ValueType>Picture</ValueType>
                </Parameter>
            </Parameter>

		</Parameter>

		<!-- Walls Dimensions -->
		<Parameter>
			<Name>Expander03</Name>
			<Text>Wall thickness</Text>
			<TextId>1025</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
            <Parameter>
                <Name>WallThicknessLongRow</Name>
				<Text>Long side</Text>
                <TextId>1023</TextId>
                <ValueType>Row</ValueType>

				<Parameter>
					<Name>WallThicknessLong</Name>
					<Text>Long side</Text>
					<TextId>1023</TextId>
					<Value>152.4</Value>
					<ImperialValue>6"</ImperialValue>
					<MinValue>0</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
                <Parameter>
                    <Name>WallThicknessLongRowPic</Name>
                    <Value>param08.png</Value>
                    <ValueType>Picture</ValueType>
                </Parameter>
            </Parameter>
            <Parameter>
                <Name>WallThicknessShortRow</Name>
				<Text>Short side</Text>
                <TextId>1024</TextId>
                <ValueType>Row</ValueType>

				<Parameter>
					<Name>WallThicknessShort</Name>
					<Text>Short side</Text>
					<TextId>1024</TextId>
					<Value>152.4</Value>
					<ImperialValue>6"</ImperialValue>
					<MinValue>0</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
                <Parameter>
                    <Name>WallThicknessShortRowPic</Name>
                    <Value>param09.png</Value>
                    <ValueType>Picture</ValueType>
                </Parameter>
            </Parameter>


		</Parameter>

		<!-- Baffles -->
		<Parameter>
			<Name>bAddBaffles</Name>
			<Text>Add baffles</Text>
			<TextId>1026</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>

		<Parameter>
			<Name>Expander04</Name>
			<Text>Baffles</Text>
			<TextId>1027</TextId>
			<Value>False</Value>
			<Visible>bAddBaffles</Visible>
			<ValueType>Expander</ValueType>

            <Parameter>
                <Name>BaffleThicknessRow</Name>
				<Text>Baffle thickness</Text>
                <TextId>1028</TextId>
                <ValueType>Row</ValueType>

				<Parameter>
					<Name>BaffleThickness</Name>
					<Text>Baffle thickness</Text>
					<TextId>1028</TextId>
					<Value>101.6</Value>
					<ImperialValue>4"</ImperialValue>
					<MinValue>50</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
                <Parameter>
                    <Name>BaffleThicknessRowPic</Name>
                    <Value>param10.png</Value>
                    <ValueType>Picture</ValueType>
                </Parameter>
            </Parameter>

            <Parameter>
                <Name>BaffleHeightRow</Name>
				<Text>Baffle height</Text>
                <TextId>1029</TextId>
                <ValueType>Row</ValueType>

				<Parameter>
					<Name>BaffleHeight</Name>
					<Text>Baffle height</Text>
					<TextId>1029</TextId>
					<Value>1219.2</Value>
					<ImperialValue>4'</ImperialValue>
					<MinValue>200</MinValue>
					<MaxValue>Height</MaxValue>
					<ValueType>Length</ValueType>
				</Parameter>
                <Parameter>
                    <Name>BaffleHeightRowPic</Name>
                    <Value>param11.png</Value>
                    <ValueType>Picture</ValueType>
                </Parameter>
            </Parameter>

			<Parameter>
				<Name>bFloorToCeilingSlot</Name>
				<Text>Floor to ceiling slot</Text>
				<TextId>1030</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>

            <Parameter>
                <Name>SlotWidthRow</Name>
				<Text>Slot width</Text>
                <TextId>1031</TextId>
                <ValueType>Row</ValueType>

				<Parameter>
					<Name>SlotWidth</Name>
					<Text>Slot width</Text>
					<TextId>1031</TextId>
					<Value>127</Value>
					<ImperialValue>5"</ImperialValue>
					<MinValue>BaffleThickness</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
                <Parameter>
                    <Name>SlotWidthRowPic</Name>
                    <Value>param12.png</Value>
                    <ValueType>Picture</ValueType>
                </Parameter>
            </Parameter>

			<Parameter>
				<Name>SlotDepthFloor</Name>
				<Text>Floor slot depth</Text>
				<TextId>1032</TextId>
				<Value>25.4</Value>
				<ImperialValue>1"</ImperialValue>
				<MinValue>0</MinValue>
				<ValueType>Length</ValueType>
			</Parameter>

            <Parameter>
                <Name>SlotDepthWallsRow</Name>
				<Text>Walls slot depth</Text>
                <TextId>1033</TextId>
                <ValueType>Row</ValueType>

				<Parameter>
					<Name>SlotDepthWalls</Name>
					<Text>Walls slot depth</Text>
					<TextId>1033</TextId>
					<Value>38.1</Value>
					<ImperialValue>1 1/2"</ImperialValue>
					<MinValue>0</MinValue>
					<MaxValue>0.5*WallThicknessLong</MaxValue>
					<ValueType>Length</ValueType>
				</Parameter>
                <Parameter>
                    <Name>SlotDepthWallsRowPic</Name>
                    <Value>param13.png</Value>
                    <ValueType>Picture</ValueType>
                </Parameter>
            </Parameter>

			<Parameter>
				<Name>BaffleToSlotExt</Name>
				<Text>Baffle to slot extension</Text>
				<TextId>1034</TextId>
				<Value>25.4</Value>
				<ImperialValue>1"</ImperialValue>
				<MinValue>0</MinValue>
				<MaxValue>SlotDepthWalls</MaxValue>
				<ValueType>Length</ValueType>
			</Parameter>

			<Parameter>
				<Name>BafflesCount</Name>
				<Text>Baffles count</Text>
				<TextId>1035</TextId>
				<Value>1</Value>
				<ValueList>1|2|3|4|5|6|7|8</ValueList>
				<ValueType>IntegerComboBox</ValueType>
			</Parameter>

			<Parameter>
				<Name>BafflesDistance</Name>
				<Text>Baffles distance</Text>
				<TextId>1036</TextId>
				<Value>[(304.8, 304.8)]</Value>
				<MinValue>.5*(SlotWidth-BaffleThickness)</MinValue>
				<ValueType>tuple(Length)</ValueType>  <!-- mixed data table-->
				<Dimensions>BafflesCount</Dimensions>
        	</Parameter>

			<Parameter>
				<Name>VaultPicture3</Name>
				<Value>VaultSettings3.png</Value>
				<Orientation>Middle</Orientation>
				<ValueType>Picture</ValueType>
			</Parameter>

		</Parameter>

		<!-- Joints Dimensions -->
		<Parameter>
			<Name>Expander05</Name>
			<Text>Joints</Text>
			<TextId>1037</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>
				<Parameter>
					<Name>JointType</Name>
					<Text>Joint type</Text>
					<TextId>1038</TextId>
					<Value>Exterior</Value>
					<ValueList>Interior|Exterior|Symmetric</ValueList>
					<ValueType>StringComboBox</ValueType>
				</Parameter>
				<Parameter>
					<Name>JointDepth</Name>
					<Text>Depth</Text>
					<TextId>1039</TextId>
					<Value>76.2</Value>
					<MinValue>0</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
					<Name>JointLength</Name>
					<Text>Length</Text>
					<TextId>1014</TextId>
					<Value>25.4</Value>
					<MinValue>10</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
					<Name>JointSlope</Name>
					<Text>Slope</Text>
					<TextId>1040</TextId>
					<Value>25.4</Value>
					<MinValue>10</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
		</Parameter>
    </Page>


	<!-- Lift up elements Page -->
	<Page>
		<Name>PageLiftingInserts</Name>
        <Text>Lifters</Text>
        <TextId>1046</TextId>

		<Parameter>
			<Name>bAddLifters</Name>
			<Text>Include lifters</Text>
			<TextId>1047</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>

		<!-- Begin hidden options section.
			 Manufacture catalog is always 0. Set "FixtureCatalog" Visibility to True
			 to grant user ability to change source of fixtures -->
			<Parameter>
            <Name>FixtureCatalog</Name>
            <Text>Fixture catalog</Text>
            <TextId>1048</TextId>
            <Value>0</Value>
            <ValueType>RadioButtonGroup</ValueType>
			<Visible>False</Visible>

            <Parameter>
                <Name>RadioButton11</Name>
                <Text>Library</Text>
                <TextId>1049</TextId>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
            </Parameter>

            <Parameter>
                <Name>RadioButton12</Name>
                <Text>Manufacturer's catalog</Text>
                <TextId>1050</TextId>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
            </Parameter>
			</Parameter>

			<!-- Fixture from Manufacturer's catalog -->
			<Parameter>
                <Name>ProductFixturePath</Name>
                <Text>Path</Text>
                <TextId>1051</TextId>
                <Value>Prod\HALFEN-DEHA\</Value>
                <ValueType>String</ValueType>
				<Visible>FixtureCatalog != 0</Visible>
            </Parameter>
            <Parameter>
                <Name>ProductFixtureGroup</Name>
                <Text>Group</Text>
                <TextId>1052</TextId>
                <Value>Deha Kugelkopftransportanker</Value>
                <ValueType>String</ValueType>
				<Visible>FixtureCatalog != 0</Visible>
            </Parameter>
            <Parameter>
                <Name>ProductFixtureElement</Name>
                <Text>Element</Text>
                <TextId>1053</TextId>
                <Value>6000-20-0240</Value>
                <ValueType>String</ValueType>
				<Visible>FixtureCatalog != 0</Visible>
            </Parameter>
		<!-- End hidden options section-->

			<!-- User defined Fixtures -->

				<Parameter>
					<Name>LifterFixturePath</Name>
					<Text>Lifter fixture (.pfx)</Text>
					<TextId>1054</TextId>
					<Value></Value>
					<ValueType>String</ValueType>
					<ValueDialog>FixtureDialog</ValueDialog>
					<Visible>FixtureCatalog == 0 and bAddLifters</Visible>
				</Parameter>

			<!-- Slabs lifters -->
			<Parameter>
				<Name>Expander20</Name>
				<Text>Slabs placement</Text>
				<TextId>1055</TextId>
				<Value>False</Value>
				<Visible>bAddLifters == True</Visible>
				<ValueType>Expander</ValueType>


				<Parameter>
					<Name>SlabLiftersDistanceInputMode</Name>
					<Text>Distance input as:</Text>
					<TextId>1056</TextId>
					<Value>Fraction of length</Value>
					<ValueList>Fraction of length|Exact distance</ValueList>
					<ValueType>StringComboBox</ValueType>

				</Parameter>

				<Parameter>
					<Name>SlabLiftersFractDistanceFromLongSide</Name>
					<Text>Distance from long side</Text>
					<TextId>1057</TextId>
					<Value>0.21</Value>
					<MinValue>0</MinValue>
					<MaxValue>0.5</MaxValue>
					<Visible>SlabLiftersDistanceInputMode == 'Fraction of length'</Visible>
					<ValueType>Double</ValueType>

				</Parameter>
				<Parameter>
					<Name>SlabLiftersFractDistanceFromShortSide</Name>
					<Text>Distance from short side</Text>
					<TextId>1058</TextId>
					<Value>0.21</Value>
					<MinValue>0</MinValue>
					<MaxValue>0.5</MaxValue>
					<Visible>SlabLiftersDistanceInputMode == 'Fraction of length'</Visible>
					<ValueType>Double</ValueType>

				</Parameter>

				<Parameter>
					<Name>SlabLiftersDistanceFromLongSide</Name>
					<Text>Distance from long side</Text>
					<TextId>1057</TextId>
					<Value>200 </Value>
					<ImperialValue>1'</ImperialValue>
					<MinValue>0</MinValue>
					<Visible>SlabLiftersDistanceInputMode == 'Exact distance'</Visible>
					<ValueType>Length</ValueType>
				</Parameter>

				<Parameter>
					<Name>SlabLiftersDistanceFromShortSide</Name>
					<Text>Distance from short side</Text>
					<TextId>1058</TextId>
					<Value>304.8</Value>
					<ImperialValue>1'</ImperialValue>
					<MinValue>0</MinValue>
					<Visible>SlabLiftersDistanceInputMode == 'Exact distance'</Visible>
					<ValueType>Length</ValueType>
				</Parameter>
			</Parameter>
			<!-- Walls lifters -->
			<Parameter>
				<Name>Expander21</Name>
				<Text>Walls placement</Text>
				<TextId>1059</TextId>
				<Value>False</Value>
				<Visible>bAddLifters == True</Visible>
				<ValueType>Expander</ValueType>

				<Parameter>
					<Name>WallLiftersIncludeTo</Name>
					<Text>Include to side</Text>
					<TextId>1060</TextId>
					<Value>Long side</Value>
					<ValueList>Long side|Short side|Both sides</ValueList>
					<ValueType>StringCombobox</ValueType>
				</Parameter>
				<Parameter>
					<Name>WallLiftersFace</Name>
					<Text>Face</Text>
					<TextId>1061</TextId>
					<Value>Outside</Value>
					<ValueList>Inside|Outside</ValueList>
					<ValueType>StringCombobox</ValueType>
				</Parameter>
				<Parameter>
					<Name>WallLiftersDistanceFromTop</Name>
					<Text>Distance from top</Text>
					<TextId>1062</TextId>
					<Value>304.8</Value>
					<ImperialValue>1'</ImperialValue>
					<MinValue>0</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>

			</Parameter>

			<!-- Foundation lifters -->
			<Parameter>
			<Name>Expander22</Name>
			<Text>Foundation lifters</Text>
			<TextId>1063</TextId>
			<Value>False</Value>
			<Visible>SplitBottom == False and bAddLifters == True</Visible>
			<ValueType>Expander</ValueType>

				<Parameter>
					<Name>FoundationLifters</Name>
					<Text>Include to</Text>
					<TextId>1064</TextId>
					<Value>Walls</Value>
					<ValueList>Walls|Slab</ValueList>
					<ValueType>StringCombobox</ValueType>
				</Parameter>

			</Parameter>


	</Page>

	<!-- Terminator Page -->
	<Page>
		<Name>PageTerminatorInserts</Name>
        <Text>Openings</Text>
        <TextId>1068</TextId>

		<Parameter>
			<Name>Expander06</Name>
			<Text>Round holes</Text>
			<TextId>1041</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

			<!-- Master parameter for round-->
			<Parameter>
				<Name>RoundHolesCnt</Name>
				<Text>Holes count</Text>
				<TextId>1042</TextId>
				<Value>1</Value>
				<MinValue>1</MinValue>
				<MaxValue>20</MaxValue>
				<ValueType>Integer</ValueType>
			</Parameter>
		</Parameter>

		#include VaultRoundHoleV2.incpyp;1-20

		<Parameter>
			<Name>Expander07</Name>
			<Text>Rectangular holes</Text>
			<TextId>1045</TextId>
			<Value>False</Value>
			<ValueType>Expander</ValueType>

			<!-- Master parameter for rect-->
			<Parameter>
				<Name>RectHolesCnt</Name>
				<Text>Holes count</Text>
				<TextId>1042</TextId>
				<Value>1</Value>
				<MinValue>1</MinValue>
				<MaxValue>20</MaxValue>
				<ValueType>Integer</ValueType>
			</Parameter>
		</Parameter>

		#include VaultRectHoleV2.incpyp;1-20

	</Page>

	<!-- Common Reinforcement Page -->
	<Page>
        <Name>PageReinforcement</Name>
        <Text>Reinf. Props</Text>
        <TextId>1069</TextId>

		<Parameter>
			<Name>CreateReinf</Name>
			<Text>Create Reinforcement</Text>
			<TextId>1070</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
		</Parameter>

		<Parameter>
			<Name>ConcrGrade</Name>
			<Text>Concrete grade</Text>
			<TextId>1071</TextId>
			<TextId>e_CONCRETE_GRADE</TextId>
			<Value>-1</Value>
			<ValueType>ReinfConcreteGrade</ValueType>
			<Visible>CreateReinf == True</Visible>
		</Parameter>

		<Parameter>
        	<Name>Separator1</Name>
        	<ValueType>Separator</ValueType>
			<Visible>CreateReinf == True</Visible>
      	</Parameter>
		<Parameter>
            <Name>ReinforcementMode</Name>
            <Text>Reinforcement mode</Text>
            <TextId>1072</TextId>
            <Value>0</Value>
			<Visible>CreateReinf == True</Visible>
            <ValueType>RadioButtonGroup</ValueType>

            <Parameter>
                <Name>ReinfBarsRadioButton</Name>
                <Text>Reinforcement bars</Text>
                <TextId>1073</TextId>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
            </Parameter>

            <Parameter>
                <Name>ReinfMeshRadioButton</Name>
                <Text>Mesh</Text>
                <TextId>1074</TextId>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
            </Parameter>
		</Parameter>

		<!-- Standart Bars reinforcement -->
		<Parameter>
			<Name>SteelGrade</Name>
			<Text>Steel grade</Text>
			<TextId>1075</TextId>
			<Value>-1</Value>
			<ValueType>ReinfSteelGrade</ValueType>
			<Visible>(CreateReinf == True) and (ReinforcementMode == 0)</Visible>
		</Parameter>

		<!--Mesh reinforcement-->
		<Parameter>
            <Name>MeshGroup</Name>
            <Text>Reinforcement mesh group</Text>
            <TextId>1076</TextId>
            <Value>-1</Value>
            <ValueType>ReinfMeshGroup</ValueType>
			<Visible>(CreateReinf == True) and (ReinforcementMode == 1)</Visible>
        </Parameter>

		<Parameter>
			<Name>MeshBendingDir</Name>
			<Text>Mesh Bending Direction</Text>
			<TextId>1077</TextId>
			<Value>Longitudinal</Value>
			<ValueList>Longitudinal|Cross</ValueList>
			<ValueType>StringComboBox</ValueType>
			<Visible>False</Visible>
		</Parameter>

		<Parameter>
			<Name>MeshOverlap</Name>
			<Text>Mesh overlap</Text>
			<TextId>1078</TextId>
			<Value>0</Value>
			<ImperialValue>0"</ImperialValue>
			<MinValue>0</MinValue>
			<ValueType>Length</ValueType>
			<Visible>(CreateReinf == True) and (ReinforcementMode == 1)</Visible>
		</Parameter>

		<!-- -->

		 <Parameter>
        	<Name>Separator1</Name>
        	<ValueType>Separator</ValueType>
      	</Parameter>

		<Parameter>
			<Name>HoleCover</Name>
			<Text>Hole cover</Text>
			<TextId>1079</TextId>
			<Value>25.4</Value>
			<ImperialValue>1"</ImperialValue>
			<ValueType>Length</ValueType>
			<Visible>(CreateReinf == True) and (ReinforcementMode == 0)</Visible>
		</Parameter>

		<Parameter>
			<Name>MinRebarSegment</Name>
			<Text>Min. bar length</Text>
			<TextId>1080</TextId>
			<Value>50.8</Value>
			<ImperialValue>2"</ImperialValue>
			<ValueType>Length</ValueType>
			<Visible>(CreateReinf == True) and (ReinforcementMode == 0)</Visible>
		</Parameter>

		<Parameter>
			<Name>AddReplacementBars</Name>
			<Text>Create Replacement bars</Text>
			<TextId>1081</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
			<Visible>(CreateReinf == True) and (ReinforcementMode == 0)</Visible>
		</Parameter>

		<Parameter>
			<Name>ReplacementBarsMultiplier</Name>
			<Text>Replacement bar multiplier 1x:</Text>
			<TextId>1082</TextId>
			<Value>1</Value>
			<ValueType>Integer</ValueType>
			<MinValue>1</MinValue>
			<Visible> CreateReinf == True and ReinforcementMode == 0 and AddReplacementBars == True </Visible>
		</Parameter>

		<Parameter>
			<Name>AddSupplementalBars</Name>
			<Text>Create Supplemental bars</Text>
			<TextId>1083</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
			<Visible> CreateReinf == True </Visible>
		</Parameter>

		<Parameter>
			<Name>C_Sup</Name>
			<Text>Supplemental bar count</Text>
			<TextId>1084</TextId>
			<Value>1</Value>
			<ValueType>Integer</ValueType>
			<MinValue>1</MinValue>
			<MaxValue>10</MaxValue>
			<Visible> CreateReinf == True and AddSupplementalBars == True </Visible>
		</Parameter>

		<Parameter>
			<Name>Sup_step</Name>
			<Text>Supplemental bar step</Text>
			<TextId>1085</TextId>
			<Value>50.8</Value>
			<ValueType>Length</ValueType>
			<MinValue>12.7</MinValue>
			<Visible> CreateReinf == True and AddSupplementalBars == True and C_Sup > 1 </Visible>
		</Parameter>

		<Parameter>
			<Name>D_Sup</Name>
			<Text>Supplemental bar size</Text>
			<TextId>1086</TextId>
			<Value>16.0</Value>
			<ValueType>ReinfBarDiameter</ValueType>
			<!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
			<Visible> CreateReinf == True and AddSupplementalBars == True </Visible>
		</Parameter>

		<Parameter>
			<Name>MinSupplSegment</Name>
			<Text>Min. supplemental bar length</Text>
			<TextId>1087</TextId>
			<Value>300</Value>
			<MinValue>304.8</MinValue>
			<ImperialValue>12"</ImperialValue>
			<ValueType>Length</ValueType>
			<Visible> CreateReinf == True and AddSupplementalBars == True </Visible>
		</Parameter>

		<Parameter>
			<Name>Expander20</Name>
			<Text>Reinforcement for round holes</Text>
			<TextId>1088</TextId>
			<Value>False</Value>
			<Visible>CreateReinf == True and AddSupplementalBars == True</Visible>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>RoundHolesSupplBarsOverlap</Name>
				<Text>Overlap</Text>
				<TextId>1089</TextId>
				<Value>127</Value>
				<MinValue>0</MinValue>
				<ImperialValue>5"</ImperialValue>
				<ValueType>Length</ValueType>
			</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander21</Name>
			<Text>Reinforcement for rectangular holes</Text>
			<TextId>1090</TextId>
			<Value>False</Value>
			<Visible>CreateReinf == True and AddSupplementalBars == True</Visible>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>RectHolesSupplBarsLength</Name>
				<Text>Bar length</Text>
				<TextId>1091</TextId>
				<Value>800</Value>
				<MinValue>304.8</MinValue>
				<ImperialValue>12"</ImperialValue>
				<ValueType>Length</ValueType>
			</Parameter>
		</Parameter>
	</Page>

	<!-- Slabs Reinforcement Page -->
	<Page>
        <Name>PageSlabsReinforcement</Name>
        <Text>Slab Reinf.</Text>
        <TextId>1092</TextId>

		<Parameter>
			<Name>SlabsReinfDisabledMsg</Name>
			<Text>Reinforcement creation disabled</Text>
			<TextId>1093</TextId>
			<ValueType>Text</ValueType>
			<Visible>CreateReinf == False</Visible>
		</Parameter>  <!-- Disable message -->
		<!--<Parameter>
			<Name>Expander29_1</Name>
			<Text>Bar configuration</Text>
			<TextId>1318</TextId>
			<Value>False</Value>
			<Visible>ReinforcementMode == 1</Visible>
			<ValueType>Expander</ValueType>
			<Parameter>
					<Name>ExteriorMeshConfiguration</Name>
					<Text>Exterior configuration</Text>
					<TextId>1319</TextId>
					<Value>0</Value>
					<ValueType>RadioButtonGroup</ValueType>
					<Visible>ReinforcementMode == 1</Visible>

					<Parameter>
						<Name>ExteriorTwoBar</Name>
						<Text>Exterior 2-Bar</Text>
						<TextId>1320</TextId>
						<Value>0</Value>
						<ValueType>RadioButton</ValueType>
					</Parameter>
					<Parameter>
						<Name>ExteriorFourBar</Name>
						<Text>Exterior 4-Bar</Text>
						<TextId>1321</TextId>
						<Value>1</Value>
						<ValueType>RadioButton</ValueType>
					</Parameter>
					<Parameter>
						<Name>ExteriorEightBar</Name>
						<Text>Exterior 8-Bar</Text>
						<TextId>1322</TextId>
						<Value>2</Value>
						<ValueType>RadioButton</ValueType>
					</Parameter>
			</Parameter>
			<Parameter>
					<Name>InteriorMeshConfiguration</Name>
					<Text>Interior configuration</Text>
					<TextId>1323</TextId>
					<Value>0</Value>
					<ValueType>RadioButtonGroup</ValueType>
					<Visible>True</Visible>

					<Parameter>
						<Name>InteriorTwoBar</Name>
						<Text>Interior 2-Bar</Text>
						<TextId>1324</TextId>
						<Value>0</Value>
						<ValueType>RadioButton</ValueType>
					</Parameter>
					<Parameter>
						<Name>InteriorFourBar</Name>
						<Text>Interior 4-Bar</Text>
						<TextId>1325</TextId>
						<Value>1</Value>
						<ValueType>RadioButton</ValueType>
					</Parameter>
			</Parameter>
		</Parameter>-->
		<!-- Top slab Bars reinforcement -->
		<Parameter>
			<Name>Expander30</Name>
			<Text>Top slab reinforcement</Text>
			<TextId>1094</TextId>
			<Value>False</Value>
			<Visible>(CreateReinf == True) and (AddTopSlab == True)</Visible>
			<ValueType>Expander</ValueType>


				<Parameter>
					<Name>TopPartConfiguration</Name>
					<Text>Configuration</Text>
					<TextId>1202</TextId>
					<Value>0</Value>
					<ValueType>RadioButtonGroup</ValueType>
					<Visible>CreateReinf == True and ReinforcementMode == 0 and not SplitTop</Visible>

					<Parameter>
						<Name>TopConfig1RadioButton</Name>
						<Text>5-bar (3 str + 2 L bars)</Text>
						<TextId>1203</TextId>
						<Value>0</Value>
						<ValueType>RadioButton</ValueType>
					</Parameter>

					<Parameter>
						<Name>TopConfig2RadioButton</Name>
						<Text>3-bar (2 L + 1 str bar)</Text>
						<TextId>1204</TextId>
						<Value>1</Value>
						<ValueType>RadioButton</ValueType>
					</Parameter>

					<Parameter>
						<Name>TopConfig3RadioButton</Name>
						<Text>2-bar (2 L bars)</Text>
						<TextId>1205</TextId>
						<Value>2</Value>
						<ValueType>RadioButton</ValueType>
					</Parameter>

					<Parameter>
						<Name>TopConfig4RadioButton</Name>
						<Text>U-bar</Text>
						<TextId>1206</TextId>
						<Value>3</Value>
						<ValueType>RadioButton</ValueType>
					</Parameter>
				</Parameter>

				<Parameter>
					<Name>ReinfMeshTypeTopSlab</Name>
					<Text>Reinforcement mesh type</Text>
					<TextId>1095</TextId>
					<Value>-1</Value>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>(CreateReinf == True) and (ReinforcementMode == 1)</Visible>
				</Parameter>


				<Parameter>
                    <Name>DX_TS</Name>
                    <Text>Y bar size</Text>
                    <TextId>1096</TextId>
                    <Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>
					<Visible>ReinforcementMode == 0 and (SplitTop or (TopPartConfiguration == 0 or TopPartConfiguration == 1))</Visible>
                    <!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
                </Parameter>

				<Parameter>
					<Name>StepX_TS</Name>
					<Text>Y bar spacing</Text>
					<TextId>1097</TextId>
					<Value>203.2</Value>
					<ImperialValue>8"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 0 and (SplitTop or (TopPartConfiguration == 0 or TopPartConfiguration == 1))</Visible>
				</Parameter>

				<Parameter>
                    <Name>DY_TS</Name>
                    <Text>X bar size</Text>
                    <TextId>1098</TextId>
                    <Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>
					<Visible>ReinforcementMode == 0 and (SplitTop or (TopPartConfiguration == 0 or TopPartConfiguration == 1))</Visible>
                    <!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
                </Parameter>

				<Parameter>
					<Name>StepY_TS</Name>
					<Text>X bar spacing</Text>
					<TextId>1099</TextId>
					<Value>203.2</Value>
					<ImperialValue>8"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 0 and (SplitTop or (TopPartConfiguration == 0 or TopPartConfiguration == 1))</Visible>
				</Parameter>

				<Parameter>
					<Name>BarCover_TS</Name>
					<Text>Cover at ends</Text>
					<TextId>1100</TextId>
					<Value>25.4</Value>
					<ImperialValue>1"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>AddTopMat_TS or SplitTop or ReinforcementMode == 1 or (TopPartConfiguration == 0 or TopPartConfiguration == 1)</Visible>
				</Parameter>

				<Parameter>
					<Name>BarCover_TSW</Name>
					<Text>Cover at ends - walls</Text>
					<TextId>1207</TextId>
					<Value>50.8</Value>
					<ImperialValue>2"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>not SplitTop</Visible>
				</Parameter>

				<Parameter>
					<Name>PlacementCoverZ_TS</Name>
					<Text>Cover to face</Text>
					<TextId>1101</TextId>
					<Value>50.8</Value>
					<ImperialValue>2"</ImperialValue>
					<ValueType>Length</ValueType>
					<!-- <Visible>AddTopMat_TS or SplitTop or ReinforcementMode == 1</Visible> -->
					<Enable>not CenterTopSlabReinf</Enable>
				</Parameter>

				<Parameter>
					<Name>CenterTopSlabReinf</Name>
					<Text>Center reinf.</Text>
					<TextId>1208</TextId>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
					<Visible>not AddTopMat_TS</Visible>
				</Parameter>

				<Parameter>
					<Name>LBarDiameterTopSlabReinf</Name>
					<Text>L-bar diameter</Text>
					<TextId>1209</TextId>
                    <Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>
					<Visible>not SplitTop and ReinforcementMode == 0 and TopPartConfiguration == 0</Visible>
				</Parameter>

				<Parameter>
					<Name>HorizontalLegTopSlabReinf</Name>
					<Text>Horizontal leg</Text>
					<TextId>1210</TextId>
					<Value>304.8</Value>
					<ImperialValue>1'</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>not SplitTop and ReinforcementMode == 0 and (TopPartConfiguration == 1 or TopPartConfiguration == 0)</Visible>
				</Parameter>

				<Parameter>
					<Name>VerticalLegTopSlabReinf</Name>
					<Text>Vertical leg</Text>
					<TextId>1211</TextId>
					<Value>304.8</Value>
					<ImperialValue>1'</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>not SplitTop and ReinforcementMode == 0 and TopPartConfiguration == 0</Visible>
				</Parameter>

				<Parameter>
					<Name>LapTopSlabReinf</Name>
					<Text>Overlap</Text>
					<TextId>1212</TextId>
					<Value>304.8</Value>
					<ImperialValue>1'</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>not SplitTop and ReinforcementMode == 0 and TopPartConfiguration == 2</Visible>
				</Parameter>

				<!--Table header-->
				<Parameter>
					<Name>Row311</Name>
					<Text> </Text>
					<TextId>1043</TextId>
					<ValueType>Row</ValueType>
					<Visible>(AddTopMat_TS or SplitTop or (TopPartConfiguration == 0 or TopPartConfiguration == 1)) and ReinforcementMode == 0</Visible>

					<Parameter>
						<Name>TSXBPCoverStartHeader</Name>
						<Value>Start cover</Value>
						<ValueType>Text</ValueType>
						<Visible>AddTopMat_TS or SplitTop or (TopPartConfiguration == 0 or TopPartConfiguration == 1)</Visible>
					</Parameter>

					<Parameter>
						<Name>TSXBPCoverEndHeader</Name>
						<Value>End cover</Value>
						<ValueType>Text</ValueType>
						<Visible>AddTopMat_TS or SplitTop or (TopPartConfiguration == 0 or TopPartConfiguration == 1)</Visible>
					</Parameter>
				</Parameter>
				<!--End table header-->

				<Parameter>
					<Name>Row312</Name>
					<Text>Y bars placement</Text>
					<TextId>1102</TextId>
					<ValueType>Row</ValueType>
					<Visible>(AddTopMat_TS or SplitTop or (TopPartConfiguration == 0 or TopPartConfiguration == 1)) and ReinforcementMode == 0</Visible>

					<Parameter>
						<Name>TSXBPCoverData</Name>
						<Text>Placement cover</Text>
						<TextId>1103</TextId>
						<Value>[(25.4|25.4)] * 1</Value>
						<ValueType>tuple(Length, Length)</ValueType>  <!-- mixed data table-->
						<MinValue>0</MinValue>
						<MaxValue>254</MaxValue>
						<Dimensions>1</Dimensions>
						<Visible>AddTopMat_TS or SplitTop or (TopPartConfiguration == 0 or TopPartConfiguration == 1)</Visible>
					</Parameter>
				</Parameter>

				<Parameter>
					<Name>Row322</Name>
					<Text>X bars placement</Text>
					<TextId>1104</TextId>
					<ValueType>Row</ValueType>
					<Visible>(AddTopMat_TS or SplitTop or (TopPartConfiguration == 0 or TopPartConfiguration == 1)) and ReinforcementMode == 0</Visible>

					<Parameter>
						<Name>TSYBPCoverData</Name>
						<Text>Placement cover</Text>
						<TextId>1103</TextId>
						<Value>[(25.4|25.4)] * 1</Value>
						<ValueType>tuple(Length, Length)</ValueType>  <!-- mixed data table-->
						<MinValue>0</MinValue>
						<MaxValue>254</MaxValue>
						<Dimensions>1</Dimensions>
						<Visible>AddTopMat_TS or SplitTop or (TopPartConfiguration == 0 or TopPartConfiguration == 1)</Visible>
					</Parameter>
				</Parameter>

				<Parameter>
					<Name>BotDir_TS</Name>
					<Text>First inner direction</Text>
					<TextId>1105</TextId>
					<Value>Y</Value>
					<ValueList>X|Y</ValueList>
					<ValueType>StringComboBox</ValueType>
					<Visible>(AddTopMat_TS or SplitTop or (TopPartConfiguration == 0 or TopPartConfiguration == 1)) and ReinforcementMode == 0</Visible>
				</Parameter>

				<Parameter>
					<Name>TopSlabReinfLayer</Name>
					<Text>Reinforcement layer</Text>
					<TextId>1157</TextId>
					<Value>3835</Value>
					<ValueType>Layer</ValueType>
				</Parameter>

				<Parameter>
					<Name>AddTopMat_TS</Name>
					<Text>Add bottom mat</Text>
					<TextId>1106</TextId>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
				</Parameter>
				<Parameter>
					<Name>AddTopAngMesh</Name>
					<Text>Add top angled meshes</Text>
					<TextId>1113</TextId>
					<Value>False</Value>
					<Visible>SplitTop == False and ReinforcementMode == 1</Visible>
					<ValueType>CheckBox</ValueType>
				</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander31</Name>
			<Text>Top slab top mat</Text>
			<TextId>1107</TextId>
			<Value>False</Value>
			<Visible>(CreateReinf == True and AddTopMat_TS) and (AddTopSlab == True)</Visible>
			<ValueType>Expander</ValueType>

				<Parameter>
					<Name>ReinfMeshTypeTopSlabTopMat</Name>
					<Text>Reinforcement mesh type</Text>
					<TextId>1095</TextId>
					<Value>-1</Value>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>(CreateReinf == True) and (ReinforcementMode == 1)</Visible>
				</Parameter>

				<Parameter>
                    <Name>DX_TS_TopMat</Name>
                    <Text>Y bar size</Text>
                    <TextId>1096</TextId>
                    <Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>
					<Visible>ReinforcementMode == 0</Visible>
					<!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
                </Parameter>

				<Parameter>
					<Name>StepX_TS_TopMat</Name>
					<Text>Y bar spacing</Text>
					<TextId>1097</TextId>
					<Value>203.2</Value>
					<ImperialValue>8"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 0</Visible>
				</Parameter>

				<Parameter>
                    <Name>DY_TS_TopMat</Name>
                    <Text>X bar size</Text>
                    <TextId>1098</TextId>
                    <Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>
					<Visible>ReinforcementMode == 0</Visible>

                    <!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
                </Parameter>

				<Parameter>
					<Name>StepY_TS_TopMat</Name>
					<Text>X bar spacing</Text>
					<TextId>1099</TextId>
					<Value>203.2</Value>
					<ImperialValue>8"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 0</Visible>
				</Parameter>

				<Parameter>
					<Name>TopSlabTopMatReinfLayer</Name>
					<Text>Reinforcement layer</Text>
					<TextId>1157</TextId>
					<Value>3835</Value>
					<ValueType>Layer</ValueType>
				</Parameter>

		</Parameter>
		<Parameter>
			<Name>Expander31</Name>
			<Text>Top angled meshes</Text>
			<TextId>1213</TextId>
			<Value>False</Value>
			<Visible>CreateReinf == True and AddTopAngMesh and SplitTop == False and ReinforcementMode == 1</Visible>
			<ValueType>Expander</ValueType>

				<Parameter>
					<Name>ReinfMeshTypeTopAngle</Name>
					<Text>Reinforcement mesh type</Text>
					<TextId>1095</TextId>
					<Value>-1</Value>
					<ValueType>ReinfMeshType</ValueType>
				</Parameter>

				<Parameter>
					<Name>WallLengthTopSlabAngMesh</Name>
					<Text>Length along wall</Text>
					<TextId>1116</TextId>
					<Value>254</Value>
					<ImperialValue>10"</ImperialValue>
					<MinValue>25.4</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
					<Name>SlabLengthTopSlabAngMesh</Name>
					<Text>Length along slab</Text>
					<TextId>1117</TextId>
					<Value>254</Value>
					<ImperialValue>10"</ImperialValue>
					<MinValue>25.4</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
		</Parameter>

		<!--Foundation slab reinforcement -->
		<Parameter>
			<Name>Expander31</Name>
			<Text>Foundation slab reinforcement</Text>
			<TextId>1108</TextId>
			<Value>False</Value>
			<Visible>CreateReinf == True</Visible>
			<ValueType>Expander</ValueType>
				<Parameter>
					<Name>AddTopMat_BS</Name>
					<Text>Add Top mat</Text>
					<TextId>1109</TextId>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
					<Enable>not (BottomPartSameAsTopCheckbox or CenterBottomSlabReinf) </Enable>
				</Parameter>

				<Parameter>
					<Name>ReinfMeshTypeFoundSlab</Name>
					<Text>Reinforcement mesh type</Text>
					<TextId>1095</TextId>
					<Value>-1</Value>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinforcementMode == 1</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<Parameter>
					<Name>FoundationPartConfiguration</Name>
					<Text>Configuration</Text>
					<TextId>1214</TextId>
					<Value>0</Value>
					<ValueType>RadioButtonGroup</ValueType>
					<Visible>CreateReinf == True and ReinforcementMode == 0 and not SplitBottom</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>

					<Parameter>
						<Name>FoundationConfig1RadioButton</Name>
						<Text>5-bar (3 str + 2 L bars)</Text>
						<TextId>1215</TextId>
						<Value>0</Value>
						<ValueType>RadioButton</ValueType>
						<Enable>not BottomPartSameAsTopCheckbox</Enable>
					</Parameter>

					<Parameter>
						<Name>FoundationConfig2RadioButton</Name>
						<Text>3-bar (2 L + 1 str bar)</Text>
						<TextId>1216</TextId>
						<Value>1</Value>
						<ValueType>RadioButton</ValueType>
						<Enable>not BottomPartSameAsTopCheckbox</Enable>
					</Parameter>

					<Parameter>
						<Name>FoundationConfig3RadioButton</Name>
						<Text>2-bar (2 L bars)</Text>
						<TextId>1217</TextId>
						<Value>2</Value>
						<ValueType>RadioButton</ValueType>
						<Enable>not BottomPartSameAsTopCheckbox</Enable>
					</Parameter>

					<Parameter>
						<Name>FoundationConfig4RadioButton</Name>
						<Text>U-bar</Text>
						<TextId>1218</TextId>
						<Value>3</Value>
						<ValueType>RadioButton</ValueType>
						<Enable>not BottomPartSameAsTopCheckbox</Enable>
					</Parameter>
				</Parameter>

				<Parameter>
                    <Name>DX_BS</Name>
                    <Text>Y Bar size</Text>
                    <TextId>1110</TextId>
                    <Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>
					<Visible>ReinforcementMode == 0 and (SplitBottom or (FoundationPartConfiguration == 0 or FoundationPartConfiguration == 1))</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
                    <!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
                </Parameter>

				<Parameter>
					<Name>StepX_BS</Name>
					<Text>Y bar spacing</Text>
					<TextId>1097</TextId>
					<Value>203.2</Value>
					<ImperialValue>8"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 0 and (SplitBottom or (FoundationPartConfiguration == 0 or FoundationPartConfiguration == 1))</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<Parameter>
                    <Name>DY_BS</Name>
                    <Text>X Bar size</Text>
                    <TextId>1111</TextId>
                    <Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>
					<Visible>ReinforcementMode == 0 and (SplitBottom or (FoundationPartConfiguration == 0 or FoundationPartConfiguration == 1))</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
                    <!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
                </Parameter>

				<Parameter>
					<Name>StepY_BS</Name>
					<Text>X bar spacing</Text>
					<TextId>1099</TextId>
					<Value>203.2</Value>
					<ImperialValue>8"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 0 and (SplitBottom or (FoundationPartConfiguration == 0 or FoundationPartConfiguration == 1))</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<Parameter>
					<Name>BarCover_BS</Name>
					<Text>Cover at ends</Text>
					<TextId>1100</TextId>
					<Value>25.4</Value>
					<ImperialValue>1"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>AddTopMat_BS or SplitBottom or (FoundationPartConfiguration == 0 or FoundationPartConfiguration == 1) or ReinforcementMode == 1</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<Parameter>
					<Name>BarCover_BSW</Name>
					<Text>Cover at ends - walls</Text>
					<TextId>1207</TextId>
					<Value>50.8</Value>
					<ImperialValue>2"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>not SplitBottom</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<Parameter>
					<Name>PlacementCoverZ_BS</Name>
					<Text>Cover to face</Text>
					<TextId>1101</TextId>
					<Value>50.8</Value>
					<ImperialValue>2"</ImperialValue>
					<ValueType>Length</ValueType>
					<!-- <Visible>AddTopMat_BS or SplitBottom or ReinforcementMode == 1</Visible> -->
					<Enable>not CenterBottomSlabReinf and not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<Parameter>
					<Name>CenterBottomSlabReinf</Name>
					<Text>Center reinf.</Text>
					<TextId>1208</TextId>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
					<Visible>not AddTopMat_BS</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<Parameter>
					<Name>LBarDiameterBottomSlabReinf</Name>
					<Text>L-bar diameter</Text>
					<TextId>1209</TextId>
                    <Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
					<Visible>not SplitBottom and ReinforcementMode == 0 and FoundationPartConfiguration == 0</Visible>
				</Parameter>

				<Parameter>
					<Name>HorizontalLegBottomSlabReinf</Name>
					<Text>Horizontal leg</Text>
					<TextId>1210</TextId>
					<Value>304.8</Value>
					<ImperialValue>1'</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>not SplitBottom and ReinforcementMode == 0 and (FoundationPartConfiguration == 1 or FoundationPartConfiguration == 0)</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<Parameter>
					<Name>VerticalLegBottomSlabReinf</Name>
					<Text>Vertical leg</Text>
					<TextId>1211</TextId>
					<Value>304.8</Value>
					<ImperialValue>1'</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>not SplitBottom and ReinforcementMode == 0 and FoundationPartConfiguration == 0</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<Parameter>
					<Name>LapBottomSlabReinf</Name>
					<Text>Overlap</Text>
					<TextId>1212</TextId>
					<Value>304.8</Value>
					<ImperialValue>1'</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>not SplitBottom and ReinforcementMode == 0 and FoundationPartConfiguration == 2</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<!--Table header-->
				<Parameter>
					<Name>Row331</Name>
					<Text> </Text>
					<TextId>1043</TextId>
					<ValueType>Row</ValueType>
					<Visible>(AddTopMat_BS or SplitBottom or (FoundationPartConfiguration == 0 or FoundationPartConfiguration == 1)) and ReinforcementMode == 0 </Visible>

					<Parameter>
						<Name>BSXBPCoverStartHeader</Name>
						<Value>Start cover</Value>
						<ValueType>Text</ValueType>
						<Visible>AddTopMat_BS or SplitBottom or (FoundationPartConfiguration == 0 or FoundationPartConfiguration == 1)</Visible>
					</Parameter>

					<Parameter>
						<Name>BSXBPCoverEndHeader</Name>
						<Value>End cover</Value>
						<ValueType>Text</ValueType>
						<Visible>AddTopMat_BS or SplitBottom or (FoundationPartConfiguration == 0 or FoundationPartConfiguration == 1)</Visible>
					</Parameter>
				</Parameter>
				<!--End table header-->

				<Parameter>
					<Name>Row332</Name>
					<Text>Y bars placement</Text>
					<TextId>1102</TextId>
					<ValueType>Row</ValueType>
					<Visible>(AddTopMat_BS or SplitBottom or (FoundationPartConfiguration == 0 or FoundationPartConfiguration == 1)) and ReinforcementMode == 0 and not BottomPartSameAsTopCheckbox</Visible>
					<Parameter>
						<Name>BSXBPCoverData</Name>
						<Text>Placement cover</Text>
						<TextId>1103</TextId>
						<Value>[(25.4|25.4)] * 1</Value>
						<ValueType>tuple(Length, Length)</ValueType>  <!-- mixed data table-->
						<MinValue>0</MinValue>
						<MaxValue>254</MaxValue>
						<Dimensions>1</Dimensions>
						<Visible>AddTopMat_BS or SplitBottom or (FoundationPartConfiguration == 0 or FoundationPartConfiguration == 1)</Visible>
					</Parameter>
				</Parameter>

				<Parameter>
					<Name>Row342</Name>
					<Text>X bars placement</Text>
					<TextId>1104</TextId>
					<ValueType>Row</ValueType>
					<Visible>(AddTopMat_BS or SplitBottom or (FoundationPartConfiguration == 0 or FoundationPartConfiguration == 1)) and ReinforcementMode == 0 and not BottomPartSameAsTopCheckbox</Visible>
					<Parameter>
						<Name>BSYBPCoverData</Name>
						<Text>Placement cover</Text>
						<TextId>1103</TextId>
						<Value>[(25.4|25.4)] * 1</Value>
						<ValueType>tuple(Length, Length)</ValueType>  <!-- mixed data table-->
						<MinValue>0</MinValue>
						<MaxValue>254</MaxValue>
						<Dimensions>1</Dimensions>
						<Visible>AddTopMat_BS or SplitBottom or (FoundationPartConfiguration == 0 or FoundationPartConfiguration == 1)</Visible>
					</Parameter>
				</Parameter>

				<Parameter>
					<Name>BotDir_BS</Name>
					<Text>First inner direction</Text>
					<TextId>1105</TextId>
					<Value>Y</Value>
					<ValueList>X|Y</ValueList>
					<ValueType>StringComboBox</ValueType>
					<Visible>(AddTopMat_BS or SplitBottom or (FoundationPartConfiguration == 0 or FoundationPartConfiguration == 1)) and ReinforcementMode == 0</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<Parameter>
					<Name>AddBotMat_BS</Name>
					<Text>Add bottom mat</Text>
					<TextId>1112</TextId>
					<Value>False</Value>
					<Visible>False</Visible>
					<ValueType>CheckBox</ValueType>
				</Parameter>
				<Parameter>
					<Name>AddBotAngMesh</Name>
					<Text>Add bottom angled meshes</Text>
					<TextId>1113</TextId>
					<Value>False</Value>
					<Visible>SplitBottom == False and ReinforcementMode == 1</Visible>
					<ValueType>CheckBox</ValueType>
				</Parameter>

				<Parameter>
					<Name>FoundationReinfLayer</Name>
					<Text>Reinforcement layer</Text>
					<TextId>1157</TextId>
					<Value>3830</Value>
					<ValueType>Layer</ValueType>
				</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander41</Name>
			<Text>Foundation slab top mat</Text>
			<TextId>1114</TextId>
			<Value>False</Value>
			<Visible>CreateReinf == True and AddTopMat_BS</Visible>
			<ValueType>Expander</ValueType>

				<Parameter>
					<Name>ReinfMeshTypeFoundSlabBotMat</Name>
					<Text>Reinforcement mesh type</Text>
					<TextId>1095</TextId>
					<Value>-1</Value>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>ReinforcementMode == 1</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<Parameter>
                    <Name>DX_BS_TopMat</Name>
                    <Text>Y bar size</Text>
                    <TextId>1096</TextId>
                    <Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>
					<Visible>ReinforcementMode == 0</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
					<!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
                </Parameter>

				<Parameter>
					<Name>StepX_BS_TopMat</Name>
					<Text>Y bar spacing</Text>
					<TextId>1097</TextId>
					<Value>203.2</Value>
					<ImperialValue>8"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 0</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<Parameter>
                    <Name>DY_BS_TopMat</Name>
                    <Text>X bar size</Text>
                    <TextId>1098</TextId>
                    <Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>
					<Visible>ReinforcementMode == 0</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
                    <!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
                </Parameter>

				<Parameter>
					<Name>StepY_BS_TopMat</Name>
					<Text>X bar spacing</Text>
					<TextId>1099</TextId>
					<Value>203.2</Value>
					<ImperialValue>8"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 0</Visible>
					<Enable>not BottomPartSameAsTopCheckbox</Enable>
				</Parameter>

				<Parameter>
					<Name>FoundationTopMatReinfLayer</Name>
					<Text>Reinforcement layer</Text>
					<TextId>1157</TextId>
					<Value>3830</Value>
					<ValueType>Layer</ValueType>
				</Parameter>
		</Parameter>
		<Parameter>
			<Name>Expander51</Name>
			<Text>Bottom angled meshes</Text>
			<TextId>1115</TextId>
			<Value>False</Value>
			<Visible>CreateReinf == True and AddBotAngMesh and SplitBottom == False and ReinforcementMode == 1</Visible>
			<ValueType>Expander</ValueType>

				<Parameter>
					<Name>ReinfMeshTypeBotAngle</Name>
					<Text>Reinforcement mesh type</Text>
					<TextId>1095</TextId>
					<Value>-1</Value>
					<ValueType>ReinfMeshType</ValueType>
				</Parameter>

				<Parameter>
					<Name>WallLengthBotSlabAngMesh</Name>
					<Text>Length along wall</Text>
					<TextId>1116</TextId>
					<Value>254</Value>
					<ImperialValue>10"</ImperialValue>
					<MinValue>25.4</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
					<Name>SlabLengthBotSlabAngMesh</Name>
					<Text>Length along slab</Text>
					<TextId>1117</TextId>
					<Value>254</Value>
					<ImperialValue>10"</ImperialValue>
					<MinValue>25.4</MinValue>
					<ValueType>Length</ValueType>
				</Parameter>
		</Parameter>
	</Page>

	<!-- Wall Reinforcement Page -->
	<Page>
        <Name>PageWallReinforcement</Name>
        <Text>Wall Reinf.</Text>
        <TextId>1118</TextId>

		<Parameter>
			<Name>WallReinfDisabledMsg</Name>
			<Text>Reinforcement creation disabled </Text>
			<TextId>1119</TextId>
			<ValueType>Text</ValueType>
			<Visible>CreateReinf == False</Visible>
		</Parameter>  <!-- Disable message -->

		<!--Walls Bars reinforcement -->
		<Parameter>
			<Name>Expander40</Name>
			<Text>Reinforcement parameters</Text>
			<TextId>1120</TextId>
			<Value>False</Value>
			<Visible>CreateReinf == True and ReinforcementMode == 0</Visible>
			<ValueType>Expander</ValueType>

			<Parameter>
				<Name>DX_W</Name>
				<Text>Vertical bar size</Text>
				<TextId>1121</TextId>
				<Value>16.0</Value>
				<ValueType>ReinfBarDiameter</ValueType>
				<!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
			</Parameter>

			<Parameter>
				<Name>StepX_W</Name>
				<Text>Vertical bar spacing</Text>
				<TextId>1122</TextId>
				<Value>203.2</Value>
				<ImperialValue>8"</ImperialValue>
				<ValueType>Length</ValueType>
			</Parameter>

			<Parameter>
				<Name>DY_W</Name>
				<Text>Horizontal bar size</Text>
				<TextId>1123</TextId>
				<Value>16.0</Value>
				<ValueType>ReinfBarDiameter</ValueType>
				<!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
			</Parameter>

			<Parameter>
				<Name>StepY_W</Name>
				<Text>Horizontal bar spacing</Text>
				<TextId>1124</TextId>
				<Value>203.2</Value>
				<ImperialValue>8"</ImperialValue>
				<ValueType>Length</ValueType>
			</Parameter>

			<Parameter>
				<Name>BarCover_W</Name>
				<Text>Cover at ends</Text>
				<TextId>1100</TextId>
				<Value>25.4</Value>
				<ImperialValue>1"</ImperialValue>
				<ValueType>Length</ValueType>
			</Parameter>

			<Parameter>
				<Name>PlacementCoverZ_W</Name>
				<Text>Cover to face</Text>
				<TextId>1101</TextId>
				<Value>50.8</Value>
				<ImperialValue>2"</ImperialValue>
				<ValueType>Length</ValueType>
				<Enable> not CenterWallReinf</Enable>
			</Parameter>
			<Parameter>
				<Name>CenterWallReinf</Name>
				<Text>Center reinf.</Text>
				<TextId>1208</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
				<Visible>True</Visible>
			</Parameter>
			<Parameter>
				<Name>BotDir_W</Name>
				<Text>First inner direction</Text>
				<TextId>1105</TextId>
				<Value>Horizontal</Value>
				<ValueList>Vertical|Horizontal</ValueList>
				<ValueType>StringComboBox</ValueType>
			</Parameter>

			<Parameter>
				<Name>bUseUbars</Name>
				<Text>Add U-bars</Text>
				<TextId>1145</TextId>
				<Value>False</Value>
				<Enable>bAddLbars == False</Enable>
				<ValueType>CheckBox</ValueType>
				<!--<Visible>SplitBottom == False or SplitTop == False</Visible>-->
			</Parameter>

			<Parameter>
				<Name>WrapBarHookLen</Name>
				<Text>Wrapped bar hook length</Text>
				<TextId>1125</TextId>
				<Value>508</Value>
				<ImperialValue>20"</ImperialValue>
				<MinValue>0</MinValue>
				<MaxValue>Length</MaxValue>
				<ValueType>Length</ValueType>
				<Visible>bUseUbars</Visible>
			</Parameter>

			<Parameter>
				<Name>bAddLbars</Name>
				<Text>Add L-bars</Text>
				<TextId>2022</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
				<Enable>bUseUbars == False</Enable>
				<!--<Visible>SplitBottom == False or SplitTop == False</Visible>-->
			</Parameter>

			<Parameter>
				<Name>AncLen</Name>
				<Text>L-bar anchorage</Text>
				<TextId>1146</TextId>
				<Value>406.4</Value>
				<ImperialValue>16"</ImperialValue>
				<ValueType>Length</ValueType>
				<Visible>bAddLbars</Visible>
			</Parameter>

			<Parameter>
				<Name>WallHorizontalHooks</Name>
				<Text>Add inner horizontal bar hook</Text>
				<TextId>1224</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
				<Visible>bWallInnerMat or bFWallInnerMat</Visible>
			</Parameter>

			<Parameter>
        		<Name>HorizontalBarHookLength</Name>
        		<Text>Horizontal bar hook length</Text>
				<TextId>1225</TextId>
        		<Value>508</Value>
        		<ValueType>Length</ValueType>
        		<MinValue>0</MinValue>
				<Visible>WallHorizontalHooks and (bWallInnerMat or bFWallInnerMat)</Visible>
      	 	</Parameter>

			<Parameter>
				<Name>WallReinfLayer</Name>
				<Text>Reinforcement layer</Text>
				<TextId>1157</TextId>
				<Value>3829</Value>
				<ValueType>Layer</ValueType>
			</Parameter>

			<Parameter>
				<Name>Expander41</Name>
				<Text>Reinforcement layer</Text>
				<TextId>1226</TextId>
				<Value>False</Value>
				<ValueType>Expander</ValueType>

				<Parameter>
					<Name>FrontWallReinfLayer</Name>
					<Text>Front wall</Text>
					<TextId>1227</TextId>
					<Value>3831</Value>
					<ValueType>Layer</ValueType>
				</Parameter>
				<Parameter>
					<Name>BackWallReinfLayer</Name>
					<Text>Back wall</Text>
					<TextId>1228</TextId>
					<Value>3832</Value>
					<ValueType>Layer</ValueType>
				</Parameter>
				<Parameter>
					<Name>LeftWallReinfLayer</Name>
					<Text>Left wall</Text>
					<TextId>1229</TextId>
					<Value>3833</Value>
					<ValueType>Layer</ValueType>
				</Parameter>
				<Parameter>
					<Name>RightWallReinfLayer</Name>
					<Text>Right wall</Text>
					<TextId>1230</TextId>
					<Value>3834</Value>
					<ValueType>Layer</ValueType>
				</Parameter>
			</Parameter>

			<Parameter>
				<Name>Expander200</Name>
				<Text>Inner mats</Text>
				<TextId>10000</TextId>
				<Value>False</Value>
				<ValueType>Expander</ValueType>
				<Parameter>
					<Name>bWallInnerMat</Name>
					<Text>Include inner mat</Text>
					<TextId>1126</TextId>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
				</Parameter>

				<Parameter>
					<Name>bFWallInnerMat</Name>
					<Text>Include base inner mat</Text>
					<TextId>1127</TextId>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
					<Visible>SplitTop == False</Visible>
				</Parameter>
			</Parameter>
		</Parameter>

		<Parameter>
			<Name>Expander41</Name>
			<Text>Inner mat parameters</Text>
			<TextId>1128</TextId>
			<Value>False</Value>
			<Visible>CreateReinf == True and (bWallInnerMat or bFWallInnerMat)</Visible>
			<ValueType>Expander</ValueType>

				<Parameter>
                    <Name>DX_InnMat</Name>
                    <Text>Vertical bar size</Text>
                    <TextId>1121</TextId>
                    <Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>
					<!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
                </Parameter>

				<Parameter>
					<Name>StepX_InnMat</Name>
					<Text>Vertical bar spacing</Text>
					<TextId>1122</TextId>
					<Value>203.2</Value>
					<ImperialValue>8"</ImperialValue>
					<ValueType>Length</ValueType>
				</Parameter>

				<Parameter>
                    <Name>DY_InnMat</Name>
                    <Text>Horizontal bar size</Text>
                    <TextId>1123</TextId>
                    <Value>16.0</Value>
                    <ValueType>ReinfBarDiameter</ValueType>

                    <!--ValueList>3.0|4.0|5.0|6.0|8.0|10.0|12.0|14.0|16.0|18.0|20.0|22.0|25.0|28.0|32.0|36.0|40.00</ValueList-->
                </Parameter>

				<Parameter>
					<Name>StepY_InnMat</Name>
					<Text>Horizontal bar spacing</Text>
					<TextId>1124</TextId>
					<Value>203.2</Value>
					<ImperialValue>8"</ImperialValue>
					<ValueType>Length</ValueType>
				</Parameter>

		</Parameter>

		<!--Walls Mesh reinforcement -->
		<Parameter>
			<Name>Expander44</Name>
			<Text>Wall mesh</Text>
			<TextId>1129</TextId>
			<Value>False</Value>
			<Visible>CreateReinf == True and ReinforcementMode == 1</Visible>
			<ValueType>Expander</ValueType>
			<Parameter>
          		<Name>WallReinfDiameterRaiserMesh</Name>
          		<Text>Bar diameter</Text>
          		<TextId>1130</TextId>
          		<Value>10.0</Value>
				<Visible>False</Visible>
          		<ValueType>ReinfBarDiameter</ValueType>
        	</Parameter>
			<Parameter>
        		<Name>BendingRoller</Name>
        		<Text>Bending roller</Text>
        		<TextId>1131</TextId>
        		<Value>4.0</Value>
        		<ValueType>ReinfBendingRoller</ValueType>
        		<Visible>False</Visible>
      		</Parameter>
			<Parameter>
          		<Name>WallExtMeshType</Name>
          		<Text>Mesh Type</Text>
          		<TextId>1132</TextId>
          		<Value>-1</Value>
          		<ImperialValue>-1</ImperialValue>
          		<ValueType>ReinfMeshType</ValueType>
        	</Parameter>
		 	<Parameter>
        		<Name>TopCoverRaiserMesh</Name>
        		<Text>Top cover</Text>
        		<TextId>1133</TextId>
        		<Value>25.4</Value>
        		<ValueType>Length</ValueType>
        		<MinValue>0</MinValue>
      	 	</Parameter>
			<Parameter>
        		<Name>BottomCoverRaiserMesh</Name>
        		<Text>Bottom cover</Text>
        		<TextId>1134</TextId>
        		<Value>25.4</Value>
        		<ValueType>Length</ValueType>
        		<MinValue>0</MinValue>
      	 	</Parameter>
			<Parameter>
        		<Name>ConcreteCoverRaiserMesh</Name>
        		<Text>Concrete cover</Text>
        		<TextId>1135</TextId>
        		<Value>50.8</Value>
        		<ValueType>Length</ValueType>
        		<MinValue>0</MinValue>
      	 	</Parameter>
			<Parameter>
        		<Name>Separator2</Name>
        		<ValueType>Separator</ValueType>
      		</Parameter>
			<Parameter>
        		<Name>SecondLayerRaiserMesh</Name>
        		<Text>Add second layer</Text>
        		<TextId>1136</TextId>
        		<Value>False</Value>
        		<ValueType>CheckBox</ValueType>
      		</Parameter>
			<Parameter>
        		<Name>SecondLayerCoverRaiserMesh</Name>
        		<Text>Cover to layer 1</Text>
        		<TextId>1137</TextId>
        		<Value>38.1</Value>
        		<ValueType>Length</ValueType>
				<Visible>SecondLayerRaiserMesh == True</Visible>
        		<MinValue>0</MinValue>
      	 	</Parameter>
		</Parameter>
		<!-- Corner mesh reinforcement -->
		<Parameter>
			<Name>Expander47</Name>
			<Text>Corner mesh</Text>
			<TextId>1138</TextId>
			<Value>False</Value>
			<Visible>CreateReinf == True and ReinforcementMode == 1</Visible>
			<ValueType>Expander</ValueType>
			<Parameter>
          		<Name>CornerReinfDiameterRaiserMesh</Name>
          		<Text>Bar diameter</Text>
          		<TextId>1130</TextId>
          		<Value>10.0</Value>
				<Visible>False</Visible>
          		<ValueType>ReinfBarDiameter</ValueType>
        	</Parameter>
			<Parameter>
          		<Name>CornerExtMeshType</Name>
          		<Text>Mesh Type</Text>
          		<TextId>1132</TextId>
          		<Value>-1</Value>
          		<ImperialValue>-1</ImperialValue>
          		<ValueType>ReinfMeshType</ValueType>
        	</Parameter>
		 	<Parameter>
        		<Name>ShortSideRaiserCornerMeshLength</Name>
        		<Text>Short wall side length</Text>
        		<TextId>1139</TextId>
        		<Value>203.2</Value>
        		<ValueType>Length</ValueType>
        		<MinValue>10</MinValue>
      	 	</Parameter>
			<Parameter>
        		<Name>LongSideRaiserCornerMeshLength</Name>
        		<Text>Long wall side length</Text>
        		<TextId>1140</TextId>
        		<Value>203.2</Value>
        		<ValueType>Length</ValueType>
        		<MinValue>10</MinValue>
      	 	</Parameter>
		</Parameter>
		<Parameter>
			<Name>Expander45</Name>
			<Text>Long walls placement</Text>
			<TextId>1141</TextId>
			<Value>False</Value>
			<Visible>CreateReinf == True and ReinforcementMode == 0</Visible>
			<ValueType>Expander</ValueType>

			<!--Table header-->
			<Parameter>
				<Name>Row421</Name>
				<Text> </Text>
				<TextId>1043</TextId>
				<ValueType>Row</ValueType>

				<Parameter>
					<Name>LWVBPCoverStartHeader</Name>
					<Value>Start cover</Value>
					<ValueType>Text</ValueType>
				</Parameter>

				<Parameter>
					<Name>LWVBPCoverEndHeader</Name>
					<Value>End cover</Value>
					<ValueType>Text</ValueType>
				</Parameter>
        	</Parameter>
			<!--End table header-->

			<Parameter>
				<Name>Row422</Name>
				<Text>Vertical placement</Text>
				<TextId>1142</TextId>
				<ValueType>Row</ValueType>

				<Parameter>
					<Name>LWVBPCoverData</Name>
					<Text>Placement cover</Text>
					<TextId>1103</TextId>
					<Value>[(25.4|25.4)] * 1</Value>
					<ValueType>tuple(Length, Length)</ValueType>  <!-- mixed data table-->
					<MinValue>0</MinValue>
					<MaxValue>254</MaxValue>
					<Dimensions>1</Dimensions>
        		</Parameter>
			</Parameter>

			<Parameter>
				<Name>Row412</Name>
				<Text>Horizontal placement</Text>
				<TextId>1143</TextId>
				<ValueType>Row</ValueType>

				<Parameter>
					<Name>LWHBPCoverData</Name>
					<Text>Placement cover</Text>
					<TextId>1103</TextId>
					<Value>[(25.4|25.4)] * 1</Value>
					<ValueType>tuple(Length, Length)</ValueType>
					<MinValue>0</MinValue>
					<MaxValue>254</MaxValue>
					<Dimensions>1</Dimensions>
        		</Parameter>
			</Parameter>

		</Parameter>

		<Parameter>
			<Name>Expander42</Name>
			<Text>Short walls placement</Text>
			<TextId>1144</TextId>
			<Value>False</Value>
			<Visible>CreateReinf == True and ReinforcementMode == 0</Visible>
			<ValueType>Expander</ValueType>

				<!--Table header-->
				<Parameter>
					<Name>Row431</Name>
					<Text> </Text>
					<TextId>1043</TextId>
					<ValueType>Row</ValueType>

					<Parameter>
						<Name>SWVBPCoverStartHeader</Name>
						<Value>Start cover</Value>
						<ValueType>Text</ValueType>
					</Parameter>

					<Parameter>
						<Name>SWVBPCoverEndHeader</Name>
						<Value>End cover</Value>
						<ValueType>Text</ValueType>
					</Parameter>
				</Parameter>
				<!--End table header-->

				<Parameter>
					<Name>Row432</Name>
					<Text>Vertical placement</Text>
					<TextId>1142</TextId>
					<ValueType>Row</ValueType>

					<Parameter>
						<Name>SWVBPCoverData</Name>
						<Text>Placement cover</Text>
						<TextId>1103</TextId>
						<Value>[(25.4|25.4)] * 1</Value>
						<ValueType>tuple(Length, Length)</ValueType>  <!-- mixed data table-->
						<MinValue>0</MinValue>
						<MaxValue>254</MaxValue>
						<Dimensions>1</Dimensions>
					</Parameter>
				</Parameter>

				<Parameter>
					<Name>Row442</Name>
					<Text>Horizontal placement</Text>
					<TextId>1143</TextId>
					<ValueType>Row</ValueType>

					<Parameter>
						<Name>SWHBPCoverData</Name>
						<Text>Placement cover</Text>
						<TextId>1103</TextId>
						<Value>[(25.4|25.4)] * 1</Value>
						<ValueType>tuple(Length, Length)</ValueType>
						<MinValue>0</MinValue>
						<MaxValue>254</MaxValue>
						<Dimensions>1</Dimensions>
					</Parameter>
				</Parameter>

		</Parameter>

		<Parameter>
			<Name>Expander43</Name>
			<Text>Baffles reinforcement</Text>
			<TextId>1147</TextId>
			<Value>False</Value>
			<Visible>bAddBaffles and CreateReinf == True</Visible>
			<ValueType>Expander</ValueType>

				<Parameter>
					<Name>D_Baffle</Name>
					<Text>Bar size</Text>
					<TextId>1148</TextId>
					<Value>10.0</Value>
					<ValueType>ReinfBarDiameter</ValueType>
					<Visible>ReinforcementMode == 0</Visible>
				</Parameter>

				<Parameter>
					<Name>StepBaffle</Name>
					<Text>Bar spacing</Text>
					<TextId>1149</TextId>
					<Value>203.2</Value>
					<ImperialValue>8"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 0</Visible>
				</Parameter>

				<Parameter>
					<Name>BarStartEndCoverBaffle</Name>
					<Text>Cover at ends</Text>
					<TextId>1100</TextId>
					<Value>25.4</Value>
					<ImperialValue>1"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 0</Visible>
				</Parameter>

				<Parameter>
					<Name>StartEndPlacementCoverBaffle</Name>
					<Text>Start/End cover</Text>
					<TextId>1150</TextId>
					<Value>50.8</Value>
					<ImperialValue>2"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 0</Visible>
				</Parameter>

				<!--mesh reinforcement params-->
				<Parameter>
					<Name>BaffleMeshType</Name>
					<Text>Mesh type</Text>
					<TextId>1151</TextId>
					<Value>-1</Value>
					<ValueType>ReinfMeshType</ValueType>
					<Visible>(CreateReinf == True) and (ReinforcementMode == 1)</Visible>
				</Parameter>
				<Parameter>
					<Name>TopMeshCoverBaffle</Name>
					<Text>Top cover</Text>
					<TextId>1133</TextId>
					<Value>50.8</Value>
					<ImperialValue>2"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 1</Visible>
				</Parameter>

				<Parameter>
					<Name>BottomMeshCoverBaffle</Name>
					<Text>Bottom cover</Text>
					<TextId>1134</TextId>
					<Value>50.8</Value>
					<ImperialValue>2"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 1</Visible>
				</Parameter>

				<Parameter>
					<Name>LeftMeshCoverBaffle</Name>
					<Text>Left cover</Text>
					<TextId>1152</TextId>
					<Value>50.8</Value>
					<ImperialValue>2"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 1</Visible>
				</Parameter>

				<Parameter>
					<Name>RightMeshCoverBaffle</Name>
					<Text>Right cover</Text>
					<TextId>1153</TextId>
					<Value>50.8</Value>
					<ImperialValue>2"</ImperialValue>
					<ValueType>Length</ValueType>
					<Visible>ReinforcementMode == 1</Visible>
				</Parameter>

				<!--table header-->
				<Parameter>
					<Name>Row112</Name>
					<Text> </Text>
					<TextId>1043</TextId>
					<Visible>ReinforcementMode == 1</Visible>
					<ValueType>Row</ValueType>

					<Parameter>
						<Name>StartCoverBaffleHeader</Name>
						<Value>Start</Value>
						<ValueType>Text</ValueType>
					</Parameter>

					<Parameter>
						<Name>EndCoverBaffleHeader</Name>
						<Value>End</Value>
						<ValueType>Text</ValueType>
					</Parameter>
        		</Parameter>

				<!--table body-->
				<Parameter>
					<Name>Row113</Name>
					<Text>Cover in thickness</Text>
					<TextId>1154</TextId>
					<Visible>ReinforcementMode == 1</Visible>
					<ValueType>Row</ValueType>

					<Parameter>
						<Name>StartCoverBaffle</Name>
						<Value>50.8</Value>
						<ValueType>Length</ValueType>
						<MinValue>0</MinValue>
					</Parameter>

					<Parameter>
						<Name>EndCoverBaffle</Name>
						<Value>50.8</Value>
						<ValueType>Length</ValueType>
						<MinValue>0</MinValue>
						<Enable>False</Enable>
					</Parameter>
				</Parameter>

				<Parameter>
					<Name>BaffleReinfLayer</Name>
					<Text>Reinforcement layer</Text>
					<TextId>1157</TextId>
					<Value>3829</Value>
					<ValueType>Layer</ValueType>
				</Parameter>

		</Parameter>

	</Page>




	<!-- Pull irons Page -->
	<Page>
		<Name>PagePullIrons</Name>
		<Text>Pull irons</Text>
		<TextId>3100</TextId>

				<Parameter>
					<Name>bAddPullSteel</Name>
					<Text>Include pull irons</Text>
					<TextId>1066</TextId>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
				</Parameter>
				<Parameter>
					<Name>PullIronPlacement</Name>
					<Text>Placement</Text>
					<TextId>3101</TextId>
					<Value>Slab</Value>
					<ValueType>StringComboBox</ValueType>
					<ValueList>Slab|Wall</ValueList>
					<Visible>bAddPullSteel == True</Visible>
				</Parameter>
				<Parameter>
					<Name>PullIronFixturePath</Name>
					<Text>Pull iron fixture (.pfx)</Text>
					<TextId>1065</TextId>
					<Value></Value>
					<ValueType>String</ValueType>
					<ValueDialog>FixtureDialog</ValueDialog>
					<Visible>bAddPullSteel == True</Visible>
				</Parameter>
				<Parameter>
					<Name>SlabCenterWallLiftersDistance</Name>
					<Text>Distance from wall</Text>
					<TextId>1067</TextId>
					<Value>304.8</Value>
					<ValueType>Length</ValueType>
					<ImperialValue>1'</ImperialValue>
					<MinValue>0</MinValue>
					<MaxValue>Width/2</MaxValue>
					<Visible>bAddPullSteel == True and PullIronPlacement == 'Slab'</Visible>
				</Parameter>
				<Parameter>
					<Name>RotAngle</Name>
					<Text>Rotation angle</Text>
					<TextId>1403</TextId>
					<Value>0</Value>
					<ValueType>Angle</ValueType>
					<Visible>bAddPullSteel == True and PullIronPlacement == 'Slab'</Visible>
				</Parameter>
				<Parameter>
					<Name>PullIronWallHeight</Name>
					<Text>Distance up from bottom</Text>
					<TextId>3102</TextId>
					<Value>304.8</Value>
					<ValueType>Length</ValueType>
					<ImperialValue>1'</ImperialValue>
					<MinValue>0</MinValue>
					<Visible>bAddPullSteel == True and PullIronPlacement == 'Wall'</Visible>
				</Parameter>
				<Parameter>
					<Name>PullIronWallSpacing</Name>
					<Text>Spacing</Text>
					<TextId>3103</TextId>
					<Value>609.6</Value>
					<ValueType>Length</ValueType>
					<ImperialValue>2'</ImperialValue>
					<MinValue>0</MinValue>
					<Visible>bAddPullSteel == True and PullIronPlacement == 'Wall'</Visible>
				</Parameter>
				<Parameter>
					<Name>PullIronFront</Name>
					<Text>Front wall</Text>
					<TextId>3104</TextId>
					<Value>True</Value>
					<ValueType>CheckBox</ValueType>
					<Visible>bAddPullSteel == True and PullIronPlacement == 'Wall'</Visible>
				</Parameter>
				<Parameter>
					<Name>PullIronBack</Name>
					<Text>Back wall</Text>
					<TextId>3105</TextId>
					<Value>True</Value>
					<ValueType>CheckBox</ValueType>
					<Visible>bAddPullSteel == True and PullIronPlacement == 'Wall'</Visible>
				</Parameter>
				<Parameter>
					<Name>PullIronLeft</Name>
					<Text>Left wall</Text>
					<TextId>3106</TextId>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
					<Visible>bAddPullSteel == True and PullIronPlacement == 'Wall'</Visible>
				</Parameter>
				<Parameter>
					<Name>PullIronRight</Name>
					<Text>Right wall</Text>
					<TextId>3107</TextId>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
					<Visible>bAddPullSteel == True and PullIronPlacement == 'Wall'</Visible>
				</Parameter>
				<Parameter>
					<Name>PullIronRotX</Name>
					<Text>Rotation about fixture X</Text>
					<TextId>3108</TextId>
					<Value>0</Value>
					<ValueType>Angle</ValueType>
					<Visible>bAddPullSteel == True and PullIronPlacement == 'Wall'</Visible>
				</Parameter>
				<Parameter>
					<Name>PullIronRotZ</Name>
					<Text>Rotation about fixture Z</Text>
					<TextId>3109</TextId>
					<Value>0</Value>
					<ValueType>Angle</ValueType>
					<Visible>bAddPullSteel == True and PullIronPlacement == 'Wall'</Visible>
				</Parameter>
	</Page>

	<!-- Unistrut Page -->
	<Page>
		<Name>PageUnistrut</Name>
		<Text>Unistrut</Text>
		<TextId>3200</TextId>

				<Parameter>
					<Name>bAddUnistrut</Name>
					<Text>Include Unistrut</Text>
					<TextId>3201</TextId>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
				</Parameter>
				<Parameter>
					<Name>UnistrutFixturePath</Name>
					<Text>Unistrut fixture (.lfx)</Text>
					<TextId>3202</TextId>
					<Value></Value>
					<ValueType>String</ValueType>
					<ValueDialog>FixtureDialog</ValueDialog>
					<Visible>bAddUnistrut == True</Visible>
				</Parameter>
				<Parameter>
					<Name>UnistrutQuantity</Name>
					<Text>Quantity per wall</Text>
					<TextId>3203</TextId>
					<Value>2</Value>
					<ValueType>Integer</ValueType>
					<MinValue>1</MinValue>
					<MaxValue>50</MaxValue>
					<Visible>bAddUnistrut == True</Visible>
				</Parameter>
				<Parameter>
					<Name>UnistrutSpacing</Name>
					<Text>Spacing</Text>
					<TextId>3204</TextId>
					<Value>609.6</Value>
					<ValueType>Length</ValueType>
					<ImperialValue>2'</ImperialValue>
					<MinValue>0</MinValue>
					<Visible>bAddUnistrut == True</Visible>
				</Parameter>
				<Parameter>
					<Name>UnistrutOffset</Name>
					<Text>Offset from edge/opening</Text>
					<TextId>3205</TextId>
					<Value>152.4</Value>
					<ValueType>Length</ValueType>
					<ImperialValue>6"</ImperialValue>
					<MinValue>0</MinValue>
					<Visible>bAddUnistrut == True</Visible>
				</Parameter>
	</Page>

	<!-- Ladder Page -->
	<Page>
		<Name>PageLadder</Name>
		<Text>Ladder</Text>
		<TextId>3300</TextId>

				<Parameter>
					<Name>bAddLadder</Name>
					<Text>Include ladder</Text>
					<TextId>3301</TextId>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
				</Parameter>
				<Parameter>
					<Name>LadderFixturePath</Name>
					<Text>Rung fixture (.pfx)</Text>
					<TextId>3302</TextId>
					<Value>USR\Library\US Toolbox\Fixtures\Buried structures\12'' Step.pfx</Value>
					<ValueType>String</ValueType>
					<ValueDialog>FixtureDialog</ValueDialog>
					<Visible>bAddLadder == True</Visible>
				</Parameter>
				<Parameter>
					<Name>LadderWall</Name>
					<Text>Wall</Text>
					<TextId>3303</TextId>
					<Value>Front wall</Value>
					<ValueType>StringComboBox</ValueType>
					<ValueList>Front wall|Back wall|Left wall|Right wall</ValueList>
					<Visible>bAddLadder == True</Visible>
				</Parameter>
				<Parameter>
					<Name>LadderSpacing</Name>
					<Text>Vertical spacing</Text>
					<TextId>3304</TextId>
					<Value>304.8</Value>
					<ValueType>Length</ValueType>
					<ImperialValue>1'</ImperialValue>
					<MinValue>0</MinValue>
					<Visible>bAddLadder == True</Visible>
				</Parameter>
				<Parameter>
					<Name>LadderFirstRung</Name>
					<Text>First rung from bottom</Text>
					<TextId>3305</TextId>
					<Value>304.8</Value>
					<ValueType>Length</ValueType>
					<ImperialValue>1'</ImperialValue>
					<MinValue>0</MinValue>
					<Visible>bAddLadder == True</Visible>
				</Parameter>
				<Parameter>
					<Name>LadderOffset</Name>
					<Text>Offset from wall center</Text>
					<TextId>3306</TextId>
					<Value>0</Value>
					<ValueType>Length</ValueType>
					<MinValue>-1000000000</MinValue>
					<MaxValue>1000000000</MaxValue>
					<Visible>bAddLadder == True</Visible>
				</Parameter>
				<Parameter>
					<Name>LadderRotX</Name>
					<Text>Rotation about fixture X</Text>
					<TextId>3307</TextId>
					<Value>0</Value>
					<ValueType>Angle</ValueType>
					<Visible>bAddLadder == True</Visible>
				</Parameter>
				<Parameter>
					<Name>LadderRotZ</Name>
					<Text>Rotation about fixture Z</Text>
					<TextId>3308</TextId>
					<Value>0</Value>
					<ValueType>Angle</ValueType>
					<Visible>bAddLadder == True</Visible>
				</Parameter>
	</Page>

	<!-- Style Page -->
	<Page>
        <Name>PageStyle</Name>
        <Text>Style</Text>
        <TextId>1155</TextId>
			<Parameter>
				<Name>Layer</Name>
				<Text>Layer</Text>
				<TextId>1156</TextId>
				<TextId>e_LAYER</TextId>
				<Value>-1</Value>
				<ValueType>Layer</ValueType>
			</Parameter>
			<Parameter>
				<Name>RLayer</Name>
				<Text>Reinforcement layer</Text>
				<TextId>1157</TextId>
				<Value>3864</Value>
				<ValueType>Layer</ValueType>
			</Parameter>
			<Parameter>
				<Name>Pen</Name>
				<Text>Pen</Text>
				<TextId>1158</TextId>
				<TextId>e_PEN</TextId>
				<Value>1</Value>
				<ValueType>Pen</ValueType>
			</Parameter>
			<Parameter>
				<Name>PenByLayer</Name>
				<Text>Pen by layer</Text>
				<TextId>1159</TextId>
				<TextId>e_PEN_BY_LAYER</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>Stroke</Name>
				<Text>Linetype</Text>
				<TextId>1160</TextId>
				<TextId>e_LINETYPE</TextId>
				<Value>1</Value>
				<ValueType>Stroke</ValueType>
			</Parameter>
			<Parameter>
				<Name>StrokeByLayer</Name>
				<Text>Linetype by layer</Text>
				<TextId>1161</TextId>
				<TextId>e_LINETYPE_BY_LAYER</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>Color</Name>
				<Text>Color</Text>
				<TextId>1162</TextId>
				<TextId>e_COLOR</TextId>
				<Value>1</Value>
				<ValueType>Color</ValueType>
			</Parameter>
			<Parameter>
				<Name>ColorByLayer</Name>
				<Text>Color by layer</Text>
				<TextId>1163</TextId>
				<TextId>e_COLOR_BY_LAYER</TextId>
				<Value>True</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>UseGlobalProperties</Name>
				<Text>Use global settings for pen, linetype, color</Text>
				<TextId>1164</TextId>
				<TextId>1001</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>UseHelpConstruction</Name>
				<Text>Construction line</Text>
				<TextId>1165</TextId>
				<TextId>e_HELPCONSTRUCTION</TextId>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>ExpanderDimPoints</Name>
				<Text>Dimension point fixtures</Text>
				<TextId>3400</TextId>
				<Value>False</Value>
				<ValueType>Expander</ValueType>

				<Parameter>
					<Name>DimPtRectCorners</Name>
					<Text>Rectangular opening corners</Text>
					<TextId>3401</TextId>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
				</Parameter>
				<Parameter>
					<Name>DimPtRectFixturePath</Name>
					<Text>Opening corner fixture</Text>
					<TextId>3402</TextId>
					<Value>USR\Library\US Toolbox\Fixtures\Marking\Dimension point.pfx</Value>
					<ValueType>String</ValueType>
					<ValueDialog>FixtureDialog</ValueDialog>
					<Visible>DimPtRectCorners == True</Visible>
				</Parameter>
				<Parameter>
					<Name>DimPtCircle</Name>
					<Text>Round openings</Text>
					<TextId>3403</TextId>
					<Value>None</Value>
					<ValueType>StringComboBox</ValueType>
					<ValueList>None|Center|Extents</ValueList>
				</Parameter>
				<Parameter>
					<Name>DimPtCircleFixturePath</Name>
					<Text>Round opening fixture</Text>
					<TextId>3404</TextId>
					<Value>USR\Library\US Toolbox\Fixtures\Marking\Dimension point.pfx</Value>
					<ValueType>String</ValueType>
					<ValueDialog>FixtureDialog</ValueDialog>
					<Visible>DimPtCircle != 'None'</Visible>
				</Parameter>
				<Parameter>
					<Name>DimPtVaultCorners</Name>
					<Text>Vault corners</Text>
					<TextId>3405</TextId>
					<Value>None</Value>
					<ValueType>StringComboBox</ValueType>
					<ValueList>None|Interior|Exterior|Both</ValueList>
				</Parameter>
				<Parameter>
					<Name>DimPtCornerFixturePath</Name>
					<Text>Vault corner fixture</Text>
					<TextId>3406</TextId>
					<Value>USR\Library\US Toolbox\Fixtures\Marking\Dimension point.pfx</Value>
					<ValueType>String</ValueType>
					<ValueDialog>FixtureDialog</ValueDialog>
					<Visible>DimPtVaultCorners != 'None'</Visible>
				</Parameter>
			</Parameter>
    </Page>

	<!-- Views Page -->
	<Page>
		<Name>PageViews</Name>
        <Text>Views</Text>
        <TextId>1166</TextId>

		<Parameter>
			<Name>bCreateViews</Name>
			<Text>Create views</Text>
			<TextId>1167</TextId>
			<Value>False</Value>
			<ValueType>CheckBox</ValueType>
			<!-- <Visible>RadioGroupCreateAs == 0</Visible> -->
		</Parameter>

		<!-- <Parameter>
			<Name>UserHelpLabel</Name>
			<Text> </Text>
			<TextId>1043</TextId>
			<Value>Views are not provided for PythonPart option.</Value>
			<ValueType>Text</ValueType>
			<Visible>RadioGroupCreateAs == 1</Visible>
		</Parameter> -->

		<Parameter>
			<Name>InitialViewOffsetVector</Name>
			<Text>Initial (top) view offset vector</Text>
			<TextId>1168</TextId>
			<Value>(0,-4978.4)</Value>
			<ValueType>Vector2D</ValueType>
			<!-- <Visible>bCreateViews==True and RadioGroupCreateAs == 0</Visible> -->
		</Parameter>

		<Parameter>
			<Name>NextViewOffsetVector</Name>
			<Text>Next view offset vector</Text>
			<TextId>1169</TextId>
			<Value>(1981.2,0)</Value>
			<ValueType>Vector2D</ValueType>
			<!-- <Visible>bCreateViews==True and RadioGroupCreateAs == 0</Visible> -->
		</Parameter>

		<Parameter>
			<Name>ViewLabelFontSize</Name>
			<Text>View label font size</Text>
			<TextId>1170</TextId>
			<Value>5</Value>
			<ValueType>Integer</ValueType>
			<!-- <Visible>bCreateViews==True and RadioGroupCreateAs == 0</Visible> -->
		</Parameter>

		<Parameter>
			<Name>FontHeightWidthRel</Name>
			<Text>Font height/width rel.</Text>
			<TextId>1171</TextId>
			<Value>1.25</Value>
			<ValueType>double</ValueType>
			<!-- <Visible>bCreateViews==True and RadioGroupCreateAs == 0</Visible> -->
		</Parameter>

		<Parameter>
			<Name>DimLineOffset</Name>
			<Text>Dimension line offset abs.</Text>
			<TextId>1172</TextId>
			<Value>609.6</Value>
			<ImperialValue>2'</ImperialValue>
			<ValueType>Length</ValueType>
			<MinValue>0</MinValue>
			<!-- <Visible>bCreateViews==True and RadioGroupCreateAs == 0</Visible> -->
		</Parameter>

	</Page>

</Element>